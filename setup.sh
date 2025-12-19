#!/usr/bin/env bash
set -euo pipefail

echo "Setting up virtual environment in .venv (Linux/macOS)..."
# Remove existing env if present
if [ -d ".venv" ]; then
  echo "Removing existing .venv/..."
  rm -rf .venv
fi

python3 -m venv .venv
# shellcheck source=/dev/null
. .venv/bin/activate
python -m pip install --upgrade pip
pip install --no-cache-dir -r requirements.txt

echo "Environment ready. To run tests: ./run_test.sh or activate .venv and run tests manually."
