#!/bin/bash
# Grade one patch without Harbor. Every call starts from clean containers.
#
# 1. A fresh agent container applies the patch to its workspace.
# 2. The workspace -- and nothing else -- is handed to a fresh verifier
#    container without network access.
#
# Usage: qc/grade.sh <task-id> <patch | "base" | "reference"> <output directory>
set -euo pipefail
source "$(dirname "$0")/engine.sh"

task="$1"
patch="$2"
out="$3"

mkdir -p "$out"
out="$(cd "$out" && pwd)"
workspace="$(mktemp -d)"
trap 'rm -rf "$workspace"' EXIT

case "$patch" in
base)
    mount=()
    cmd='true'
    ;;
reference)
    mount=(-v "$repo/tasks/$task/solution:/solution:ro")
    cmd='bash /solution/solve.sh'
    ;;
*)
    mount=(-v "$(realpath "$patch"):/submission.patch:ro")
    cmd='git apply --whitespace=nowarn /submission.patch'
    ;;
esac

engine run --rm --network none "${mount[@]}" -v "$workspace:/out" \
    "$task-agent" bash -c "$cmd && tar -C /app/svcs --exclude=.git -cf /out/workspace.tar ."

mkdir "$workspace/svcs"
tar -C "$workspace/svcs" -xf "$workspace/workspace.tar"

engine run --rm --network none \
    -v "$workspace/svcs:/app/svcs:ro" -v "$out:/logs/verifier" \
    "$task-verifier" bash /tests/test.sh
