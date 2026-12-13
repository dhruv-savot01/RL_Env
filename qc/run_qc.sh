#!/bin/bash
# Run the quality control matrix of one task and write tasks/<task-id>/qc/.
#
# Base and reference are graded REPEATS times (default: 3) to detect flaky
# tests, every patch in qc/variants once. Each run uses fresh containers. Fails
# if a score differs from qc/expected_scores.json.
#
# Usage: qc/run_qc.sh <task-id>
set -euo pipefail
source "$(dirname "$0")/engine.sh"

task="$1"
repeats="${REPEATS:-3}"
dir="$repo/tasks/$task/qc"
logs="$(mktemp -d)"
trap 'rm -rf "$logs"' EXIT

rm -rf "$dir/results"
mkdir -p "$dir/results"

grade() {
    local name="$1" patch="$2"
    echo "== $name"
    "$repo/qc/grade.sh" "$task" "$patch" "$logs/$name" | tee "$logs/$name.txt"
    mkdir "$dir/results/$name"
    cp "$logs/$name/reward.json" "$logs/$name/report.json" "$dir/results/$name/"
}

for i in $(seq "$repeats"); do
    grade "base-$i" base
    grade "reference-$i" reference
done
for patch in "$dir"/variants/*.patch; do
    grade "$(basename "$patch" .patch)" "$patch"
done

python3 "$repo/qc/summarize.py" \
    "$dir/results" "$dir/expected_scores.json" "$dir/RESULTS.md"
