import os
import subprocess
import sys
from pathlib import Path

def run_tests():
    # Paths
    venv_python = Path('.venv/Scripts/python.exe') if os.name == 'nt' else Path('.venv/bin/python')
    tests_dir = Path('tests')
    logs_dir = Path('logs')
    log_file = logs_dir / 'test_run.log'

    # Create logs directory if not exists
    logs_dir.mkdir(exist_ok=True)

    # Check if venv exists
    if not venv_python.exists():
        print("Virtual environment not found. Please run setup.sh or setup.bat first.")
        return

    # Set environment for PYTHONPATH
    env = os.environ.copy()
    env['PYTHONPATH'] = str(Path.cwd())

    # Run each test file
    with open(log_file, 'w') as log:
        log.write("Test Run Log\n")
        log.write("=" * 50 + "\n")
        for test_file in tests_dir.glob('*.py'):
            log.write(f"Running {test_file.name}...\n")
            try:
                result = subprocess.run([str(venv_python), str(test_file)], capture_output=True, text=True, timeout=60, env=env)
                log.write("STDOUT:\n" + result.stdout + "\n")
                log.write("STDERR:\n" + result.stderr + "\n")
                if result.returncode == 0:
                    log.write("PASSED\n")
                else:
                    log.write("FAILED\n")
            except subprocess.TimeoutExpired:
                log.write("TIMEOUT\n")
            except Exception as e:
                log.write(f"ERROR: {e}\n")
            log.write("-" * 30 + "\n")

    print(f"Tests completed. Check {log_file} for results.")

if __name__ == "__main__":
    run_tests()