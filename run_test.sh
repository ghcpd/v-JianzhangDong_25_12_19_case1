#!/bin/bash

# Test runner script for Linux/macOS

echo "Running tests..."

# Activate virtual environment
source .venv/bin/activate

# Run tests
for test_file in tests/*.py; do
    echo "Running $test_file..."
    python "$test_file"
done

echo "Tests completed."