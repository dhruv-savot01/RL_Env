"""
Turn a directory of graded runs into a Markdown table and compare the scores
with the expected ones. Exits with an error if a score is a surprise.

Usage: summarize.py <results directory> <expected_scores.json> <output file>
"""

import io
import json
import os
import re
import sys


def problems(report):
    """
    Yield one line per failed check.
    """
    for criterion in report["criteria"]:
        for check in criterion["checks"]:
            if check["passed"]:
                continue

            evidence = check["evidence"]
            what = check["type"]
            if check["type"] == "hidden_tests":
                first, message = sorted(evidence["problems"].items())[0]
                what = "%s: %d of %d fail, e.g. `%s` (%s)" % (
                    check["file"],
                    len(evidence["problems"]),
                    evidence["expected"],
                    first.split("::")[1],
                    message.replace("|", "\\|"),
                )
            elif check["type"] == "own_tests":
                what = (
                    "submitted tests fail with the change"
                    if evidence["problems_with_change"]
                    else "submitted tests don't fail without the change"
                )
            elif check["type"] == "existing_tests":
                what = "existing tests fail: %s" % ", ".join(
                    sorted(evidence["problems"])
                )
            elif check["type"] == "coverage_of_added_code":
                what = "added code without coverage: %s" % evidence
            else:
                what = "%s: %s" % (check["type"], evidence)
            yield "**%s** -- %s" % (criterion["id"], what)


def main(results, expected, out):
    with io.open(expected, encoding="utf8") as f:
        expected = json.load(f)
    surprises = []
    runs = []
    for name in sorted(os.listdir(results)):
        with io.open(
            os.path.join(results, name, "report.json"), encoding="utf8"
        ) as f:
            runs.append((name, json.load(f)))

    ids = [c["id"] for c in runs[0][1]["criteria"]]
    lines = ["# QC results: %s" % runs[0][1]["task"], ""]
    lines.append("| run | expected | score | reward | %s |" % " | ".join(ids))
    lines.append("|---" * (len(ids) + 4) + "|")
    for name, report in runs:
        marks = ["pass" if c["passed"] else "FAIL" for c in report["criteria"]]
        # base-1, base-2, ... are repetitions of base
        want = expected[re.sub(r"-[0-9]+$", "", name)]
        if want != report["score"]:
            surprises.append("%s: %d, not %d" % (name, report["score"], want))
        lines.append(
            "| %s | %d | %d | %d | %s |"
            % (
                name,
                want,
                report["score"],
                report["success"],
                " | ".join(marks),
            )
        )
    lines += ["", "## Why runs lost points"]
    for name, report in runs:
        found = list(problems(report))
        if found:
            lines += ["", "### %s" % name, ""]
            lines += ["- %s" % p for p in found]

    with io.open(out, "w", encoding="utf8") as f:
        f.write(u"\n".join(lines) + u"\n")

    if surprises:
        sys.exit("unexpected scores:\n" + "\n".join(surprises))
    print("all %d scores are as expected" % len(runs))


main(*sys.argv[1:])
