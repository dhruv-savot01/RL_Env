# Design decisions

Liitos engineering assessment, Track 03 (FrontierCode 2.0-style task creation).

This document records every design decision behind the two tasks, the options that were rejected, and the reason. Each decision has a number so that it can be referred to in a review.

**Guiding rule: no ad-hoc heuristics.** Every check in the grader follows from a sentence in the agent instruction or from a written rule of the project. Where a check has a limitation, it is stated here instead of being patched with a special case.

## 1. Codebase

### D1. Both tasks use *svcs*

[svcs](https://github.com/hynek/svcs) is a service locator: it creates services such as database connections for a request, shares them within the request, and cleans them up at the end.

| Criterion from the brief | svcs |
|---|---|
| Maintained | Last commit two days before the base was chosen |
| License | MIT |
| Usable test suite | 207 tests, about one second |
| Documented conventions | Detailed `CONTRIBUTING.md`: tests and docs are a hard rule, 100% coverage, changelog format, docstring tags |
| Small but real | About 2,600 lines of source, four framework integrations |

*Rejected:* `pluggy` and `cachetools` (both were read; *svcs* offered more parallel sync and async code paths with cleanup rules), and large projects such as `trio` (slow to understand and review).

### D2. One repository for two tasks

The tasks are independent: separate instructions, images, tests, and rubrics, and neither solution helps with the other. One repository halves the environment risk and lets a reviewer learn one codebase. *Cost:* less variety than two repositories.

### D3. Base commit

`39bafc76243668cbcc1e484ab06ab067268cdefb` was the tip of `main` when work started. No later upstream history existed that could contain a solution.

## 2. Choice of problems

### D4. Problems were found by reading the code, not the issue tracker

Each problem was reproduced with a script on the base commit first. A keyword search of the project's issues and pull requests (*concurrent, gather, cleanup order, cancel, race, lock, circular, reentrant, BaseException* and others) found no report or fix. The search covers issues and pull requests on GitHub, not discussions elsewhere.

### D5. Task 1: `svcs-concurrent-aget`

Concurrent `aget()` calls for one service create it several times. The happy path is easy to fix. The difficulty comes from requirements that interact:

- The caller that creates the service may be cancelled while others wait for it.
- Factories acquire other services, so waiting callers can form a circle across tasks.
- The creation must stay in the task of a caller, because cancel scopes and task groups must be exited by the task that entered them. This rules out the obvious fix, a shared background task.
- `aget()` works without *asyncio* today and has to keep doing so without contention.

### D6. Task 2: `svcs-reliable-cleanup`

Four defects break one promise, "your services are cleaned up". The difficulty is thoroughness: the promise has to hold in four closing methods and five places that enter context managers. According to the FrontierCode 2.0 post, missed sibling code paths are the most common failure of strong models.

### D7. What was left out on purpose

Behavior that is debatable is declared out of scope in the instruction instead of being graded: closing a container while `aget()` is running, threads, and what synchronous `get()` does during an asynchronous creation.

## 3. Instructions

### D8. Everything that is graded is written down

Every hidden test belongs to a numbered requirement or to the section "What must not change". The rubric names that section for each criterion. Traps are stated openly; for example, the instruction says that circles closed by concurrent callers must not hang.

### D9. Behavior is specified, implementation is not

The instruction doesn't mention futures, locks, or wait-for graphs. Where several behaviors are reasonable, the instruction allows them: any exception type is fine for circles, running the factory again after a cancellation is fine, and any of several interruptions may be raised.

### D10. The definition of done repeats the project's own rules

Coverage, lint, types, changelog, and `versionchanged` tags come from `CONTRIBUTING.md`. The instruction adds only what an agent can't know: the next version number and that there is no pull request number yet.

## 4. Environment

### D11. Everything is pinned

| What | How |
|---|---|
| Base image | Digest of `python:3.13-bookworm` |
| Repository | Full commit hash, verified during the build |
| Dependencies | The project's own `uv.lock`, installed with `uv sync --frozen` |
| Installer | `uv==0.11.32` |

The full Python image is used because it already contains git. No `apt-get` means no unpinned system packages.

### D12. The build fails if the starting point is unhealthy

The agent image runs the test suite, ruff, and mypy while it is built. A broken environment is found at build time and can't be mistaken for a failed solution.

### D13. Upstream history is removed

The image contains one commit without a remote. Agents can use `git diff` but can't look up later changes.

## 5. Grader

### D14. Separate verifier container

The agent container and the verifier container are built from different Dockerfiles. Hidden tests, rubric, and reference solution never enter the agent image. Only the final working tree crosses the border.

### D15. The submission is graded as a patch on a clean base

The verifier computes the difference between the submitted tree and the base commit and applies it to pristine clones. Changes to installed packages or caches in the agent's container have no effect. `pyproject.toml`, `tox.ini`, and `uv.lock` are always taken from the base commit, so checks can't be configured away.

### D16. Hidden tests use only the public API

No test imports a private name, inspects the patch, or compares an error message. This is proven with a second, structurally different solution for each task that also earns 100 points (D26).

### D17. Synchronization with events instead of sleeps

Tests control the order of concurrent steps with events. The only time limit, 10 seconds, turns a deadlock into a failure; correct solutions finish within milliseconds. This keeps the result independent of the speed of the machine.

### D18. All expected tests must have run

The verifier compares test results with a fixed list of test names. A submission that ends the test process early doesn't pass.

### D19. The agent's tests are tested

The submitted test suite must pass with the submitted package and fail with the package of the base commit. This is FrontierCode's "reverse-classical" check. *Limitation:* a test that merely imports a new private helper also fails on the base commit. The coverage check (D20) compensates for that.

### D20. Coverage of added code

All lines and branches added to `src/svcs` must be covered, measured with the project's own coverage settings. Only added code counts, because the base commit contains branches for other Python versions that can't run in the image.

### D21. Documentation checks are minimal and literal

Two facts are checked: the new changelog lines name the affected methods, and their docstrings contain `versionchanged:: 26.3.0`. Both are requested literally in the instruction. The quality of the prose isn't graded, because it can't be graded deterministically.

### D22. No LLM judge

FrontierCode uses LLM reviewers for style. The brief allows subjective review only as a supplement. Leaving it out keeps every grade reproducible. *Cost:* poor naming or an overly complicated design isn't penalized.

### D23. Broken graders are not failed submissions

If the verifier itself fails, it exits with an error and writes no reward. Failures are never silently turned into a zero.

## 6. Scoring

### D24. Blockers

A criterion is a blocker if a maintainer couldn't merge the patch and fix the problem on the way: wrong behavior, regressions, or missing regression tests. Lint, types, coverage gaps, and documentation are quick follow-ups, so they cost points but don't block.

### D25. Weights and threshold

| Criterion | Task 1 | Task 2 | Blocker |
|---|---|---|---|
| Required behavior | 20 + 20 + 20 | 15 + 15 + 20 + 10 | yes |
| Compatibility and existing tests | 15 | 15 | yes |
| Own regression tests | 10 | 10 | yes |
| CI gates: lint, types, coverage | 8 | 8 | no |
| Documentation | 7 | 7 | no |

Success means that no blocker failed and the score is at least 90. With weights of 8 and 7, one open follow-up is acceptable (92 or 93 points), two are not (85 points). The rubric was committed before the first model run.

The verifier reports `reward` (0 or 1), `score` (0 to 1), and one value per criterion. There is no partial credit within a criterion.

## 7. Quality control

### D26. What was graded besides the reference

| Patch | Purpose | Expected |
|---|---|---|
| Untouched base, three times | Tests fail for the intended reason | 0 |
| Reference, three times | The task is solvable and the grader is stable | 100 |
| Valid alternative | Other designs are accepted | 100 |
| Reference without tests | Missing tests block | 0 |
| Task 1: lock per type, background task, first caller's future | The three obvious fixes | 0 |
| Task 2: registries forgotten, only cancellation handled | Incomplete fixes | 0 |
| Early exit: the package ends the test process with "success" | Tests can't be skipped (D18) | 0 |
| Lint errors, hidden by changed project settings | Checks can't be configured away (D15); one follow-up is acceptable | 92 |
| Lint errors and no changelog entry | Two follow-ups are too many (D25) | 85 |

The expected score of every patch is stored in `qc/expected_scores.json`, and `qc/run_qc.sh` fails if a score differs. All 27 scores (14 for Task 1, 13 for Task 2) match. See `tasks/*/qc/RESULTS.md`.

### D27. Wrong patches are complete otherwise

The patches called *wrong* contain tests, changelog entries, and clean code. They fail only because of their behavior, which shows that the behavioral criteria do the work.

## 8. Calibration

### D28. Isolation of solvers

Every attempt runs in a new container without network. A proxy outside of the container connects to the model API and refuses everything else; its log is part of the results. Solvers have no access to this repository, to each other, or to settings and memories of the host. Web tools are disabled.

### D29. Same conditions for all attempts

Same image, instruction, model, effort, tools, and time limit. The exact command is in `calibration/run_attempt.sh`. `calibration/run_batch.sh` runs two attempts at a time and stops if the API cuts one off, because the first batch of five parallel attempts hit the usage limit of the account.

### D30. Valid and invalid attempts

An attempt is valid if the agent stopped on its own accord or used up its 60 minutes; the time limit is part of the task, so whatever is in the workspace then is graded. Usage limits and API errors make an attempt invalid. Invalid attempts are kept in `calibration/runs/invalid` and don't count for pass@k. This rule was fixed before the first verdict was known.

### D31. The task is not adjusted to observed solutions

The rubric and the hidden tests are not tightened to reject solutions that were seen in calibration. If a task turned out to be too easy, the remedy would be more realistic scope followed by new attempts.

### D32. Successes are reviewed as well

The source changes of every passing patch were reviewed, and the commands in every transcript were searched for access to the solution or the hidden tests. A pass rate only means something if the passes are deserved. All five were.

### D33. A missed target is reported, not hidden

Task 1 turned out to be too easy for the tested model. Making the tests stricter until attempts fail would turn a fair task into an unfair one, so the result stays as it is. The lesson for the next task: a fair instruction that lists every difficult interaction also removes the work of finding them. Difficulty has to come from code that must be explored.

## 9. Open points

- **Task 1 misses the difficulty target.** Claude Opus 5.5 solved it in five of five valid attempts (pass@1 = 100%, target: below 40%). `calibration/ANALYSIS.md` explains why.
- **Harbor's network policies weren't exercised.** Both tasks run end to end with Harbor 0.28 (reference: 1, no change: 0). The development machine can't start Harbor's network helper, so the network settings were removed from a temporary copy for these runs. See `qc/harbor/README.md`.
- **Task 2 is a prototype in the sense of the brief.** Its grader and reference are validated, but no model has attempted it.
- **One model only.** The solver and the author of the tasks are the same model, Claude Opus 5.5. Other models may do worse or better.

