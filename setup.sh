#!/usr/bin/env bash
set -euo pipefail
# Create a fresh virtual environment in .venv and install requirements
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
echo "Environment set up in .venv/"
