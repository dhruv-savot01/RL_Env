#!/bin/bash
# Apply the reference solution to the workspace.
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
cd /app/uvicorn
git apply --whitespace=nowarn "$here/reference.patch"
