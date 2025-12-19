#!/usr/bin/env bash
set -euo pipefail

# Use .venv python if available, otherwise system python
if [ -x ".venv/bin/python" ]; then
  PY=.venv/bin/python
else
  PY=$(which python || true)
fi

mkdir -p logs
LOG=logs/test_run.log
echo "Test run: $(date)" > "$LOG"
echo "Using interpreter: $($PY --version 2>&1)" >> "$LOG"
echo "Using pip: $($PY -m pip --version 2>&1)" >> "$LOG"

echo "Running tests..." | tee -a "$LOG"
for t in tests/*.py; do
  echo "--- Running $t ---" | tee -a "$LOG"
  $PY "$t" >> "$LOG" 2>&1 || echo "Test $t failed (exit $?)" | tee -a "$LOG"
done

echo "Tests complete. Logs at $LOG"
