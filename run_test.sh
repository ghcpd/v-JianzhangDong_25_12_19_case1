#!/usr/bin/env bash
set -euo pipefail

mkdir -p logs

# Ensure tests can import local package
export PYTHONPATH="$(pwd)"

if [ -x ".venv/bin/python" ]; then
  PY=.venv/bin/python
else
  PY=$(which python)
fi

# Run each test script and append to logs/test_run.log
for f in tests/*.py; do
  echo "=== Running $f ===" | tee -a logs/test_run.log
  PYTHONPATH="$(pwd)" "$PY" "$f" 2>&1 | tee -a logs/test_run.log
done

echo "Tests complete. Logs written to logs/test_run.log"
