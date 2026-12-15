#!/bin/bash
# Run several solver attempts, at most JOBS (default: 2) at a time.
#
# Stops starting new attempts as soon as one was cut off by the API -- usually
# because of a usage limit -- because the next ones would be cut off as well.
# Attempts that already have a verdict are skipped, so a batch can be resumed.
#
# Usage: calibration/run_batch.sh <task-id> <model> <effort> <run-id>...
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
task="$1" model="$2" effort="$3"
shift 3
runs="${RUNS:-$here/runs}/$task"
export here task model effort runs

attempt() {
    local out="$runs/$1"
    if [ -e "$out/verdict.txt" ]; then
        echo "$1: already done"
        return
    fi
    "$here/run_attempt.sh" "$task" "$model" "$effort" "$1" >/dev/null 2>&1 || true
    if ! grep '"type":"result"' "$out/transcript.jsonl" | grep -q '"is_error":false'; then
        echo "$1: cut off; not starting further attempts"
        # Tells xargs to stop.
        exit 255
    fi
    echo "$1: $(tail -n 1 "$out/verdict.txt")"
}
export -f attempt

printf '%s\n' "$@" | xargs -P "${JOBS:-2}" -I{} bash -c 'attempt {}'
