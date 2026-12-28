#!/bin/sh
# Reproduces every check. Needs only Python 3 (standard library). Exits non-zero on the first failure.
set -e
cd "$(dirname "$0")"
mkdir -p logs
PY=${PYTHON:-python3}
$PY check_steps.py > logs/check_steps.log 2>&1 || { cat logs/check_steps.log; exit 1; }
$PY check_bounds.py > logs/check_bounds.log 2>&1 || { cat logs/check_bounds.log; exit 1; }
cat logs/check_steps.log logs/check_bounds.log
grep -q '^check_steps: OK' logs/check_steps.log
grep -q '^check_bounds: OK' logs/check_bounds.log
echo ALL OK
