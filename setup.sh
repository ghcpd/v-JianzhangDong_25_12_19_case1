#!/usr/bin/env bash
set -euo pipefail

# Create a clean virtual environment in .venv and install dependencies
if [ -d ".venv" ]; then
  echo "Removing existing .venv..."
  rm -rf .venv
fi

python -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "Environment created in .venv"
