#!/bin/bash
# Grade a patch the way Harbor would: apply it in the agent image, copy the
# working tree out, and run the verifier image on it without network.
#
#   qc/run_qc.sh <name> [patch]     (no patch = the untouched base commit)
#
# Results go to qc/results/<name>/.
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
name="$1"
patch="${2:-}"
out="$here/results/$name"
work="$(mktemp -d)"
trap 'docker run --rm -v "$work:/w" uvicorn-h2-slow-downloads-agent rm -rf /w/tree >/dev/null 2>&1 || true; rm -rf "$work"' EXIT

rm -rf "$out"
mkdir -p "$out" "$work/tree"
if [ -n "$patch" ]; then cp "$patch" "$work/submission.patch"; else : > "$work/submission.patch"; fi

docker run --rm -v "$work:/w" uvicorn-h2-slow-downloads-agent bash -c '
    set -e
    cd /app/uvicorn
    if [ -s /w/submission.patch ]; then git apply /w/submission.patch; fi
    tar --exclude=.git --exclude=__pycache__ --exclude=".coverage*" -cf - . | tar -xf - -C /w/tree
'

docker run --rm --network none \
    -v "$work/tree:/app/uvicorn:ro" \
    -v "$out:/logs/verifier" \
    uvicorn-h2-slow-downloads-verifier /tests/test.sh | tee "$out/verdict.txt"
