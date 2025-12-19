@echo off
where conda >nul 2>&1 || (
  echo conda not found. Install Miniconda/Anaconda and re-run this script.& exit /b 1
)
conda env create -f environment.yml
echo Created conda environment 'project-env'. Use: conda activate project-env
