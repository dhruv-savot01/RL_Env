#!/bin/bash
# Build the agent and verifier images of one task.
#
# Usage: qc/build.sh <task-id>
set -euo pipefail
source "$(dirname "$0")/engine.sh"

task="$1"
dir="$repo/tasks/$task"

# tests/ is the build context of the verifier, so it needs its own copy.
cmp "$dir/rubric.json" "$dir/tests/rubric.json"

engine build --network host -t "$task-agent" "$dir/environment"
engine build --network host -t "$task-verifier" "$dir/tests"
