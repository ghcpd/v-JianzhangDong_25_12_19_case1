#!/bin/bash

# Test runner script for Linux/macOS
# Runs all test cases in the tests/ directory

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TESTS_DIR="$SCRIPT_DIR/tests"
LOGS_DIR="$SCRIPT_DIR/logs"

# Create logs directory if it doesn't exist
mkdir -p "$LOGS_DIR"

# Activate virtual environment if it exists
if [ -d ".venv" ]; then
    source .venv/bin/activate
    echo "Using virtual environment at: $(pwd)/.venv"
fi

echo "Running tests from: $TESTS_DIR"
echo "Logging to: $LOGS_DIR/test_run.log"

# Run tests with Python
python "$SCRIPT_DIR/auto_test.py" 2>&1

echo "Test execution completed. Check $LOGS_DIR/test_run.log for details."
