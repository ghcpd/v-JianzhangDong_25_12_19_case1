@echo off

REM Test runner script for Windows

echo Running tests...

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Run tests
for %%f in (tests\*.py) do (
    echo Running %%f...
    python %%f
)

echo Tests completed.