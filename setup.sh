#!/bin/bash

# Setup script for Linux/macOS
# Creates a virtual environment and installs all dependencies

set -e

echo "Setting up Python environment..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.14 or later."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "Detected Python version: $PYTHON_VERSION"

# Remove existing .venv if it exists
if [ -d ".venv" ]; then
    echo "Removing existing virtual environment..."
    rm -rf .venv
fi

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

echo "Environment setup complete!"
echo "Virtual environment location: $(pwd)/.venv"
echo "Python executable: $(which python)"
echo "Pip version: $(pip --version)"

# Display activation instruction
echo ""
echo "To activate the virtual environment, run:"
echo "  source .venv/bin/activate"
