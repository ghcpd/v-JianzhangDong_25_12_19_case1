#!/usr/bin/env bash
set -euo pipefail
if ! command -v conda >/dev/null 2>&1; then
  echo "conda not found. Install Miniconda or Anaconda, then re-run this script."
  exit 1
fi
conda env create -f environment.yml
echo "Created conda environment 'project-env'. Activate it with: conda activate project-env" 
