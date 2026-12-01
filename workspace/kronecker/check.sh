#!/usr/bin/env bash
# Portable wrapper: use PYTHON (default python) to run check.py.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="${PYTHON:-python}"
exec "$PY" "$HERE/check.py" "$@"
