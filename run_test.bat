@echo off
if not exist logs mkdir logs

rem Ensure local package is importable
set "PYTHONPATH=%CD%"

if exist .venv\Scripts\python.exe (
  set "PY=.venv\Scripts\python.exe"
) else (
  for /f "tokens=1" %%i in ('where python') do set "PY=%%i" & goto :found
)
:found

for %%f in (tests\*.py) do (
  echo === Running %%f === >> logs\test_run.log
  "%PY%" -c "import sys,os; sys.path.insert(0, r'%CD%'); exec(open(r'%%f').read())" >> logs\test_run.log 2>&1
)

echo Tests complete. Logs written to logs\test_run.log
