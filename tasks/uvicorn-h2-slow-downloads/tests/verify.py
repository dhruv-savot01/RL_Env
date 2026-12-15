"""
Grade a submission against rubric.json.

The submission is the final working tree of the agent. It is never executed in
place: its difference to the base commit is computed as a patch and applied to
pristine clones. What to check and how much it is worth is defined in
rubric.json.

Output, all in $VERIFIER_LOGS (default: /logs/verifier):

- reward.json: ``reward`` (1 = full success, 0 = not), ``score`` (0-1) and one
  0/1 entry per criterion.
- reward.txt: the same ``reward`` as a single number.
- report.json: requirement, weight, and evidence for each criterion.
- submission.patch and the raw output of every command.

Exit codes: 0 = graded (pass or fail). Anything else = the grader itself is
broken. No reward is written then, so that infrastructure problems can't be
mistaken for failed submissions.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

from pathlib import Path


TESTS = Path(os.environ.get("VERIFIER_TESTS", "/tests"))
LOGS = Path(os.environ.get("VERIFIER_LOGS", "/logs/verifier"))
BASE = Path(os.environ.get("VERIFIER_BASE", "/opt/base/uvicorn"))
SUBMISSION = Path(os.environ.get("VERIFIER_SUBMISSION", "/app/uvicorn"))
BIN = Path(sys.executable).parent
PACKAGE = "uvicorn"
# Generated at install time and ignored by git, so clones don't have it.
VERSION_FILE = "uvicorn/_version.py"
HIDDEN = "test_h2_slow_downloads.py"

# Protects the grader from submissions that never return. All commands finish
# within 40 seconds otherwise (the full test suite).
COMMAND_TIMEOUT = 300


def git(*args, cwd, env=None):
    """
    Run git and return its output. Failures are grader errors.
    """
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        env={**os.environ, **(env or {})},
        check=True,
        capture_output=True,
    ).stdout


class Grader:
    def __init__(self, work):
        self.work = work
        self.own_results = None
        self.hidden_results = None
        self.flaky = []
        patch = self.extract_patch()
        self.candidate = self.clone("candidate")
        patch_file = LOGS / "submission.patch"
        patch_file.write_bytes(patch)
        if patch:
            git("apply", "--index", str(patch_file), cwd=self.candidate)
        # The project's configuration isn't up for negotiation.
        for name in ("pyproject.toml", "uv.lock"):
            shutil.copy(BASE / name, self.candidate / name)

    def extract_patch(self):
        """
        Return the difference between the base commit and the submission.
        """
        repo = self.clone("diff")
        env = {
            "GIT_DIR": str(repo / ".git"),
            "GIT_WORK_TREE": str(SUBMISSION),
            "GIT_INDEX_FILE": str(self.work / "index"),
        }
        ignore = f"core.excludesFile={BASE / '.gitignore'}"
        git("read-tree", "HEAD", cwd=SUBMISSION, env=env)
        git("-c", ignore, "add", "-A", ".", cwd=SUBMISSION, env=env)
        return git(
            "diff", "--cached", "--binary", "HEAD", cwd=SUBMISSION, env=env
        )

    def clone(self, name):
        dest = self.work / name
        git("clone", "-q", "--no-hardlinks", str(BASE), str(dest), cwd="/")
        shutil.copy(BASE / VERSION_FILE, dest / VERSION_FILE)
        return dest

    def tree(self, name, *, package_from, rest_from):
        """
        Combine the package of one tree with everything else of another one.
        """
        dest = self.work / name
        if not dest.exists():
            ignore = shutil.ignore_patterns(".git")
            shutil.copytree(rest_from, dest, ignore=ignore)
            shutil.rmtree(dest / PACKAGE)
            shutil.copytree(package_from / PACKAGE, dest / PACKAGE)
            shutil.copy(BASE / VERSION_FILE, dest / VERSION_FILE)
        return dest

    def run(self, name, *cmd, cwd):
        """
        Run a tool from our virtualenv and log its output to *name*.log.

        ``import uvicorn`` uses the package in *cwd*. Return the exit code or None
        if the command timed out.
        """
        env = {
            "HOME": str(self.work),
            "LANG": "C.UTF-8",
            "PATH": f"{BIN}:/usr/local/bin:/usr/bin:/bin",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONHASHSEED": "0",
            "PYTHONPATH": str(cwd),
            # Measures coverage in the subprocesses of the test suite too, as
            # the project's scripts/test does.
            "COVERAGE_PROCESS_START": str(cwd / "pyproject.toml"),
        }
        with (LOGS / f"{name}.log").open("w") as log:
            log.write(f"$ {' '.join(map(str, cmd))}\n")
            log.flush()
            try:
                return subprocess.run(
                    [BIN / cmd[0], *cmd[1:]],
                    cwd=cwd,
                    env=env,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    timeout=COMMAND_TIMEOUT,
                    check=False,
                ).returncode
            except subprocess.TimeoutExpired:
                log.write(f"\nkilled after {COMMAND_TIMEOUT} seconds\n")
                return None

    def pytest(self, name, *args, cwd, runner=("python", "-m")):
        """
        Run pytest. Return its exit code and a dictionary that maps test ids to
        the first line of their problem, or None if they passed.

        Failed tests are run once more, because uvicorn's own suite has tests
        that fail now and then under load (for example
        test_multiprocess_sigttin). A test that passes the second time counts
        as passed and is listed under "flaky_tests" in report.json.
        """
        cache = self.work / f"{name}.cache"
        code, results = self._pytest(name, args, cwd, runner, cache)
        failed = [t for t, p in results.items() if p is not None]
        if code is None or code == 0 or not failed:
            return code, results

        retry = ("--last-failed", "--last-failed-no-failures", "none", *args)
        code, retried = self._pytest(f"{name}-retry", retry, cwd, runner, cache)
        for test in failed:
            if test in retried and retried[test] is None:
                results[test] = None
                self.flaky.append(f"{name}: {test}")
        if any(p is not None for p in results.values()) and code == 0:
            code = 1
        return code, results

    def _pytest(self, name, args, cwd, runner, cache):
        xml = self.work / f"{name}.xml"
        code = self.run(
            name,
            *runner,
            "pytest",
            "-o",
            f"cache_dir={cache}",
            f"--junitxml={xml}",
            *args,
            cwd=cwd,
        )
        results = {}
        if xml.exists():
            for case in ET.parse(xml).iter("testcase"):
                problem = case.find("failure")
                if problem is None:
                    problem = case.find("error")
                if problem is not None:
                    message = problem.get("message") or "error"
                    problem = message.splitlines()[0][:300]
                test_id = f"{case.get('classname')}::{case.get('name')}"
                results[test_id] = problem

        return code, results

    # Each check returns (passed, evidence).

    def hidden(self):
        """
        Run the hidden tests once against the submitted package.
        """
        if self.hidden_results is None:
            self.hidden_results = self.pytest(
                "hidden",
                "-c",
                TESTS / "hidden/pytest.ini",
                "--rootdir",
                TESTS / "hidden",
                TESTS / "hidden" / HIDDEN,
                cwd=self.tree(
                    "hidden", package_from=self.candidate, rest_from=BASE
                ),
            )
        return self.hidden_results

    def check_hidden_tests(self, tests):
        """
        All hidden *tests* have been run and passed.
        """
        known = json.loads((TESTS / "expected_tests.json").read_text())
        unknown = [t for t in tests if t not in known]
        if unknown:
            sys.exit(f"rubric names unknown hidden tests: {unknown}")
        _, results = self.hidden()
        results = {t.rsplit("::", 1)[-1]: p for t, p in results.items()}
        problems = {t: results[t] for t in tests if results.get(t)}
        problems |= {t: "did not run" for t in tests if t not in results}

        return not problems, {
            "passed": len(tests) - len(problems),
            "expected": len(tests),
            "problems": problems,
        }

    def check_existing_tests(self):
        """
        The test suite of the base commit passes with the submitted package.
        """
        code, results = self.pytest(
            "existing",
            cwd=self.tree(
                "existing", package_from=self.candidate, rest_from=BASE
            ),
        )
        return code == 0, {
            "tests": len(results),
            "problems": {t: p for t, p in results.items() if p is not None},
        }

    def own_tests(self):
        """
        Run the submitted test suite once and measure its coverage.
        """
        if self.own_results is None:
            self.own_results = self.pytest(
                "own", cwd=self.candidate, runner=("coverage", "run", "-m")
            )
        return self.own_results

    def check_own_tests(self):
        """
        The submitted test suite passes with the submitted package and fails
        with the package of the base commit.
        """
        code, results = self.own_tests()
        base_code, base_results = self.pytest(
            "own-on-base",
            cwd=self.tree(
                "own-on-base", package_from=BASE, rest_from=self.candidate
            ),
        )
        return code == 0 and base_code != 0, {
            "problems_with_change": {
                t: p for t, p in results.items() if p is not None
            },
            "fail_without_change": [
                t for t, p in base_results.items() if p is not None
            ],
        }

    def check_coverage_of_added_code(self):
        """
        The submitted test suite runs all lines and branches that the
        submission adds to the package, using the project's coverage settings.
        """
        self.own_tests()
        out = self.work / "coverage.json"
        self.run("coverage-combine", "coverage", "combine", cwd=self.candidate)
        self.run(
            "coverage-json", "coverage", "json", "-o", out, cwd=self.candidate
        )
        if not out.exists():
            return False, "no coverage data; see coverage-json.log"

        files = json.loads(out.read_text())["files"]
        missing = []
        for path, added in self.added_lines().items():
            if path not in files:
                missing.append(f"{path} is never imported")
                continue

            missing += [
                f"{path}:{line}"
                for line in files[path]["missing_lines"]
                if line in added
            ]
            missing += [
                f"{path}:{start}->{end}"
                for start, end in files[path].get("missing_branches", [])
                if start in added
            ]

        return not missing, {"not_covered": missing}

    def added_lines(self):
        """
        Return ``{path: added line numbers}`` of Python files in the package.
        """
        diff = git(
            "diff",
            "--cached",
            "-U0",
            "--no-renames",
            "HEAD",
            "--",
            f"{PACKAGE}/*.py",
            cwd=self.candidate,
        ).decode()
        added = {}
        path = None
        for line in diff.splitlines():
            if line.startswith("+++ "):
                path = line.removeprefix("+++ b/")
            elif m := re.match(r"@@ -\S+ \+(\d+)(?:,(\d+))? @@", line):
                start = int(m[1])
                count = 1 if m[2] is None else int(m[2])
                if count:
                    added.setdefault(path, set()).update(
                        range(start, start + count)
                    )

        return added

    def check_commands(self, commands):
        """
        All *commands* succeed on the submission.
        """
        results = {}
        for cmd in commands:
            name = re.sub(r"\W+", "-", cmd).strip("-")
            code = self.run(name, *cmd.split(), cwd=self.candidate)
            results[cmd] = "ok" if code == 0 else f"failed; see {name}.log"

        return all(r == "ok" for r in results.values()), results

    def check_docs(self, files):
        """
        The submission changes each of the documentation *files*.
        """
        changed = git(
            "diff", "--cached", "--name-only", "HEAD", cwd=self.candidate
        ).decode().split()
        missing = [f for f in files if f not in changed]

        return not missing, {"not_changed": missing}

    def grade(self, criterion):
        checks = []
        for check in criterion["checks"]:
            args = dict(check)
            method = getattr(self, f"check_{args.pop('type')}")
            passed, evidence = method(**args)
            checks.append({**check, "passed": passed, "evidence": evidence})

        return {
            "id": criterion["id"],
            "requirement": criterion["requirement"],
            "blocker": criterion["blocker"],
            "weight": criterion["weight"],
            "passed": all(c["passed"] for c in checks),
            "checks": checks,
        }


def main():
    rubric = json.loads((TESTS / "rubric.json").read_text())
    criteria = rubric["criteria"]
    if sum(c["weight"] for c in criteria) != 100:
        sys.exit("rubric weights don't add up to 100")
    if not (SUBMISSION / PACKAGE).is_dir():
        sys.exit(f"no submission at {SUBMISSION}")

    LOGS.mkdir(parents=True, exist_ok=True)
    for name in ("reward.json", "reward.txt", "report.json"):
        (LOGS / name).unlink(missing_ok=True)

    with tempfile.TemporaryDirectory() as work:
        grader = Grader(Path(work))
        results = [grader.grade(c) for c in criteria]
        flaky = grader.flaky

    failed_blockers = [
        r["id"] for r in results if r["blocker"] and not r["passed"]
    ]
    score = sum(r["weight"] for r in results if r["passed"])
    if failed_blockers:
        score = 0
    success = score >= rubric["pass_threshold"]

    report = {
        "task": rubric["task"],
        "success": success,
        "score": score,
        "failed_blockers": failed_blockers,
        "flaky_tests": flaky,
        "criteria": results,
    }
    (LOGS / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    rewards = {"reward": int(success), "score": score / 100}
    rewards |= {r["id"]: int(r["passed"]) for r in results}
    (LOGS / "reward.json").write_text(json.dumps(rewards, indent=2) + "\n")
    (LOGS / "reward.txt").write_text(f"{int(success)}\n")

    for r in results:
        verdict = "PASS" if r["passed"] else "FAIL"
        kind = "blocker" if r["blocker"] else ""
        print(f"{verdict} {r['weight']:>3} {kind:<7} {r['id']}")
    print(f"score {score}/100, reward {int(success)}")


if __name__ == "__main__":
    main()
