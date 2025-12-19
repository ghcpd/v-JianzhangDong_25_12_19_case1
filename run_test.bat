@echo off
REM Test runner script for Windows
REM Runs all test cases in the tests/ directory

setlocal enabledelayedexpansion

cd /d "%~dp0"

set TESTS_DIR=%CD%\tests
set LOGS_DIR=%CD%\logs
set VENV_DIR=%CD%\.venv

REM Create logs directory if it doesn't exist
if not exist "%LOGS_DIR%" mkdir "%LOGS_DIR%"

REM Activate virtual environment if it exists
if exist "%VENV_DIR%" (
    call "%VENV_DIR%\Scripts\activate.bat"
    echo Using virtual environment at: %VENV_DIR%
)

echo Running tests from: %TESTS_DIR%
echo Logging to: %LOGS_DIR%\test_run.log

REM Run tests with Python
python "%CD%\auto_test.py"

echo Test execution completed. Check %LOGS_DIR%\test_run.log for details.
pause
