#!/bin/bash
# Verifier entry point. Exits non-zero without writing a reward if the grader
# itself is broken; see verify.py.
set -euo pipefail

exec /opt/venv/bin/python -I /tests/verify.py
