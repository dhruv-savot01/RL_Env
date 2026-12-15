#!/bin/bash
# Run one independent solver attempt with Claude Code and grade it.
#
# The solver container is created from the agent image and gets nothing but the
# instruction, the Claude Code binary, the login (read-only), and a socket to
# proxy.py, which only connects to the model API. It can't see this repository,
# other attempts, or settings, memories, and connectors of the host.
#
# Usage: calibration/run_attempt.sh <task-id> <model> <effort> <run-id>
#
# Needs a logged-in Claude Code and Python 3.11+ ($PYTHON, default: python3).
set -euo pipefail
source "$(dirname "$0")/../qc/engine.sh"

task="$1"
model="$2"
effort="$3"
run_id="$4"

time_limit=3600
port=3128
config="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
claude="$(readlink -f "$(command -v claude)")"
out="${RUNS:-$repo/calibration/runs}/$task/$run_id"
container="solver-$task-$run_id"
sockets="$(mktemp -d)"

mkdir -p "$out"
"${PYTHON:-python3}" "$repo/calibration/proxy.py" serve "$sockets/api" \
    >"$out/network.log" &
proxy=$!
cleanup() {
    kill "$proxy" || true
    engine rm -f "$container" >/dev/null 2>&1 || true
    rm -rf "$sockets"
}
trap cleanup EXIT

started="$(date -u +%FT%TZ)"
status=0
engine run --name "$container" --network none \
    -v "$claude:/usr/local/bin/claude:ro" \
    -v "$config/.credentials.json:/root/.claude/.credentials.json:ro" \
    -v "$repo/calibration/proxy.py:/run/proxy.py:ro" \
    -v "$sockets:/run/api:ro" \
    -v "${INSTRUCTION:-$repo/tasks/$task/instruction.md}:/run/instruction.md:ro" \
    -e "HTTPS_PROXY=http://127.0.0.1:$port" \
    -e CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1 \
    -e DISABLE_AUTOUPDATER=1 \
    "$task-agent" bash -c "
        python3 /run/proxy.py forward /run/api/api $port &
        sleep 1
        timeout $time_limit claude --print --verbose \
            --output-format stream-json --no-session-persistence \
            --model $model --effort $effort --strict-mcp-config \
            --tools Bash,Read,Edit,Write,Glob,Grep \
            --allowedTools Bash,Read,Edit,Write,Glob,Grep \
            < /run/instruction.md
    " >"$out/transcript.jsonl" 2>"$out/stderr.log" || status=$?
finished="$(date -u +%FT%TZ)"

cat >"$out/meta.json" <<EOF
{
  "task": "$task",
  "run_id": "$run_id",
  "model": "$model",
  "effort": "$effort",
  "harness": "Claude Code $(claude --version | cut -d' ' -f1)",
  "time_limit_sec": $time_limit,
  "started": "$started",
  "finished": "$finished",
  "exit_status": $status
}
EOF

mkdir "$sockets/workspace"
engine cp "$container:/app/uvicorn" "$sockets/workspace/"
rm -rf "$sockets/workspace/uvicorn/.git"

engine run --rm --network none \
    -v "$sockets/workspace/uvicorn:/app/uvicorn:ro" -v "$out:/logs/verifier" \
    "$task-verifier" bash /tests/test.sh | tee "$out/verdict.txt"
