"""
Turn raw solver attempts into sanitized logs and a results table.

Usage: summarize.py <runs/task-id directory>   (needs Python 3.8+)

Writes log.md to each run and RESULTS.md to the directory. The raw
transcript.jsonl stays local: it contains session and account metadata. log.md
only contains what the agent said and did, with long tool results shortened.
"""

import json
import sys

from collections import defaultdict
from math import comb
from pathlib import Path


SHOWN = 1500


def shorten(text):
    if len(text) <= SHOWN:
        return text
    half = SHOWN // 2
    cut = len(text) - 2 * half
    return f"{text[:half]}\n[... {cut} characters omitted ...]\n{text[-half:]}"


def quote(text):
    return "\n".join(f"    {line}" for line in text.splitlines())


def content_blocks(event):
    content = event.get("message", {}).get("content", [])
    return [] if isinstance(content, str) else content


def write_log(run, meta, events):
    lines = [f"# {meta['task']}: {meta['run_id']}", ""]
    for event in events:
        for block in content_blocks(event):
            if block["type"] == "text":
                lines += [block["text"], ""]
            elif block["type"] == "tool_use":
                args = dict(block["input"])
                args.pop("description", None)
                lines += [f"**{block['name']}**", ""]
                for key, value in args.items():
                    value = value if isinstance(value, str) else str(value)
                    lines += [quote(f"{key}: {value}")]
                lines.append("")
            elif block["type"] == "tool_result":
                result = block.get("content") or ""
                if isinstance(result, list):
                    result = "\n".join(r.get("text", "") for r in result)
                lines += ["Result:", "", quote(shorten(result)), ""]
    (run / "log.md").write_text("\n".join(lines), encoding="utf8")


def failed_assertions(report):
    for criterion in report["criteria"]:
        for check in criterion["checks"]:
            if check["passed"]:
                continue
            problems = check["evidence"]
            if check["type"] in ("hidden_tests", "existing_tests"):
                problems = [
                    f"{test.replace('::', '.py::', 1)}: {message}"
                    for test, message in sorted(problems["problems"].items())
                ]
            else:
                problems = [f"{check['type']}: {json.dumps(problems)}"]
            for problem in problems:
                yield criterion["id"], problem


def main(directory):
    runs = []
    for run in sorted(p for p in directory.iterdir() if p.is_dir()):
        meta = json.loads((run / "meta.json").read_text())
        events = [
            json.loads(line)
            for line in (run / "transcript.jsonl").read_text().splitlines()
            if line.startswith("{")
        ]
        write_log(run, meta, events)
        final = next((e for e in events if e["type"] == "result"), None)
        # An attempt is valid if the agent has stopped on its own accord or has
        # used up its time (exit status of timeout(1)): the time limit is part
        # of the task. Everything else is a problem of the infrastructure.
        timed_out = meta["exit_status"] == 124
        valid = timed_out or (final is not None and not final["is_error"])
        report = json.loads((run / "report.json").read_text())
        runs.append((meta, final, valid, report))

    lines = [
        f"# Solver attempts: {directory.name}",
        "",
        "| run | model | effort | harness | valid | reward | score "
        "| failed criteria | turns | minutes | output tokens |",
        "|---" * 11 + "|",
    ]
    counts = defaultdict(list)
    for meta, final, valid, report in runs:
        if valid:
            counts[meta["model"], meta["effort"]].append(report["success"])
        failed = [c["id"] for c in report["criteria"] if not c["passed"]]
        row = [
            meta["run_id"],
            meta["model"],
            meta["effort"],
            meta["harness"],
            "yes" if valid else "NO",
            int(report["success"]),
            report["score"],
            ", ".join(failed) or "none",
            final["num_turns"] if final else "?",
            round(final["duration_ms"] / 60000, 1) if final else "?",
            final["usage"]["output_tokens"] if final else "?",
        ]
        lines.append(f"| {' | '.join(map(str, row))} |")

    lines += [
        "",
        "| model | effort | valid attempts (n) | successes (c) "
        "| pass@1 = c/n | pass@3 = 1 - C(n-c,3)/C(n,3) |",
        "|---" * 6 + "|",
    ]
    for (model, effort), results in counts.items():
        n, c = len(results), sum(results)
        at_3 = f"{1 - comb(n - c, 3) / comb(n, 3):.0%}" if n >= 3 else "n < 3"
        lines.append(
            f"| {model} | {effort} | {n} | {c} | {c / n:.0%} | {at_3} |"
        )

    lines += ["", "## Failed assertions"]
    for meta, _, _, report in runs:
        lines += ["", f"### {meta['run_id']}", ""]
        lines += [
            f"- **{criterion}** `{problem}`"
            for criterion, problem in failed_assertions(report)
        ] or ["None."]

    (directory / "RESULTS.md").write_text(
        "\n".join(lines) + "\n", encoding="utf8"
    )
    print("\n".join(lines))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
