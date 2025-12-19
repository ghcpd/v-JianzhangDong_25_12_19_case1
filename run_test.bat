@echo off
REM Use .venv interpreter if present
if exist .venv\Scripts\python.exe (
  set "PY=.venv\Scripts\python.exe"
) else (
  where python >nul 2>nul && set "PY=python" || (echo No python found & exit /b 1)
)












echo Tests complete. Logs at %LOG%)  %PY% "%%f" >> "%LOG%" 2>&1 || echo Test %%f failed >> "%LOG%"  echo --- Running %%f --- >> "%LOG%"for %%f in (tests\*.py) do (echo Running tests... >> "%LOG%"%PY% -m pip --version >> "%LOG%" 2>&1%PY% --version >> "%LOG%" 2>&1nif not exist logs mkdir logs
nset LOG=logs\test_run.log
necho Test run: %DATE% %TIME% > "%LOG%"