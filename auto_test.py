#!/usr/bin/env python
"""
Auto test runner for executing all test cases in the tests/ directory.
Automatically detects the virtual environment and logs results.
"""

import os
import sys
import logging
import subprocess
import importlib.util
from pathlib import Path
from datetime import datetime


def setup_logging(logs_dir):
    """Configure logging to file and console."""
    os.makedirs(logs_dir, exist_ok=True)
    log_file = os.path.join(logs_dir, "test_run.log")
    
    # Create logger
    logger = logging.getLogger("auto_test")
    logger.setLevel(logging.DEBUG)
    
    # Remove existing handlers
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
    
    # File handler
    file_handler = logging.FileHandler(log_file, mode='a', encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    
    # Console handler with UTF-8 encoding
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    if sys.platform == "win32":
        # Enable UTF-8 output on Windows
        os.environ['PYTHONIOENCODING'] = 'utf-8'
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger, log_file


def get_python_info():
    """Get Python version and executable path."""
    import subprocess as sp
    try:
        version = sys.version
        executable = sys.executable
        pip_version = sp.check_output([executable, "-m", "pip", "--version"], 
                                     universal_newlines=True).strip()
        return {
            'executable': executable,
            'version': version,
            'pip_version': pip_version
        }
    except Exception as e:
        return {'error': str(e)}


def discover_tests(tests_dir):
    """Discover all test files in the tests directory."""
    test_files = []
    tests_path = Path(tests_dir)
    
    if not tests_path.exists():
        return test_files
    
    for test_file in sorted(tests_path.glob("test_*.py")):
        test_files.append(test_file)
    
    # Also look for case_*.py files
    for test_file in sorted(tests_path.glob("case_*.py")):
        if test_file not in test_files:
            test_files.append(test_file)
    
    return test_files


def run_test_file(test_file, venv_python, project_root):
    """Run a single test file."""
    try:
        # Set up environment with PYTHONPATH including project root
        env = os.environ.copy()
        env['PYTHONPATH'] = str(project_root) + os.pathsep + env.get('PYTHONPATH', '')
        
        result = subprocess.run(
            [str(venv_python), str(test_file)],
            capture_output=True,
            text=True,
            timeout=300,  # 5 minute timeout per test
            cwd=str(project_root),  # Run from project root to make app module importable
            env=env  # Pass environment with updated PYTHONPATH
        )
        return {
            'success': result.returncode == 0,
            'stdout': result.stdout,
            'stderr': result.stderr,
            'returncode': result.returncode
        }
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'stdout': '',
            'stderr': f'Test timed out after 300 seconds',
            'returncode': -1
        }
    except Exception as e:
        return {
            'success': False,
            'stdout': '',
            'stderr': str(e),
            'returncode': -1
        }


def main():
    """Main test execution function."""
    # Setup paths
    script_dir = Path(__file__).parent.resolve()
    tests_dir = script_dir / "tests"
    logs_dir = script_dir / "logs"
    venv_dir = script_dir / ".venv"
    
    # Determine Python executable
    if venv_dir.exists():
        if sys.platform == "win32":
            venv_python = venv_dir / "Scripts" / "python.exe"
        else:
            venv_python = venv_dir / "bin" / "python"
    else:
        venv_python = Path(sys.executable)
    
    # Setup logging
    logger, log_file = setup_logging(str(logs_dir))
    
    # Log header
    logger.info("=" * 80)
    logger.info(f"Test Execution Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 80)
    
    # Log environment information
    python_info = get_python_info()
    logger.info("\nEnvironment Information:")
    logger.info(f"  Python Executable: {python_info.get('executable', 'N/A')}")
    logger.info(f"  Python Version: {python_info.get('version', 'N/A').split(chr(10))[0]}")
    logger.info(f"  Pip Version: {python_info.get('pip_version', 'N/A')}")
    logger.info(f"  Virtual Environment: {venv_dir}")
    logger.info(f"  Tests Directory: {tests_dir}")
    logger.info(f"  Project Root: {script_dir}")
    logger.info(f"  Logs File: {log_file}")
    
    # Discover tests
    logger.info("\n" + "=" * 80)
    logger.info("Discovering tests...")
    logger.info("=" * 80)
    test_files = discover_tests(str(tests_dir))
    
    if not test_files:
        logger.warning("No test files found in tests/ directory")
        logger.info("\nTest Execution Completed")
        return 1
    
    logger.info(f"Found {len(test_files)} test file(s):")
    for test_file in test_files:
        logger.info(f"  - {test_file.name}")
    
    # Run tests
    logger.info("\n" + "=" * 80)
    logger.info("Running tests...")
    logger.info("=" * 80)
    
    results = {}
    passed_count = 0
    failed_count = 0
    
    for test_file in test_files:
        logger.info(f"\nExecuting: {test_file.name}")
        result = run_test_file(test_file, venv_python, script_dir)
        results[test_file.name] = result
        
        if result['success']:
            logger.info(f"  [PASSED]")
            passed_count += 1
        else:
            logger.error(f"  [FAILED] (exit code: {result['returncode']})")
            failed_count += 1
        
        if result['stdout']:
            logger.info("  STDOUT:")
            for line in result['stdout'].split('\n'):
                if line.strip():
                    logger.info(f"    {line}")
        
        if result['stderr']:
            logger.error("  STDERR:")
            for line in result['stderr'].split('\n'):
                if line.strip():
                    logger.error(f"    {line}")
    
    # Summary
    logger.info("\n" + "=" * 80)
    logger.info("Test Summary")
    logger.info("=" * 80)
    logger.info(f"Total Tests: {len(test_files)}")
    logger.info(f"Passed: {passed_count}")
    logger.info(f"Failed: {failed_count}")
    logger.info(f"Success Rate: {(passed_count / len(test_files) * 100):.1f}%" if test_files else "N/A")
    logger.info(f"\nTest Execution Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 80)
    
    return 0 if failed_count == 0 else 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
