#!/usr/bin/env python3
import os
import sys
import subprocess
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
VENV_PY = os.path.join(ROOT, '.venv', 'Scripts', 'python.exe') if os.name == 'nt' else os.path.join(ROOT, '.venv', 'bin', 'python')
LOG_DIR = os.path.join(ROOT, 'logs')
LOG_FILE = os.path.join(LOG_DIR, 'test_run.log')
TEST_DIR = os.path.join(ROOT, 'tests')

os.makedirs(LOG_DIR, exist_ok=True)

def write_log(text):
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(text + '\n')

if __name__ == '__main__':
    start = datetime.utcnow().isoformat() + 'Z'
    write_log('='*80)
    write_log(f'Start test run: {start}')
    # Determine python and pip versions using the venv python if available
    python_exe = VENV_PY if os.path.exists(VENV_PY) else sys.executable
    try:
        py_ver = subprocess.check_output([python_exe, '--version'], stderr=subprocess.STDOUT, text=True).strip()
    except Exception as e:
        py_ver = f'Error getting python version: {e}'
    try:
        pip_ver = subprocess.check_output([python_exe, '-m', 'pip', '--version'], stderr=subprocess.STDOUT, text=True).strip()
    except Exception as e:
        pip_ver = f'Error getting pip version: {e}'

    write_log(f'Python: {py_ver}')
    write_log(f'Pip: {pip_ver}')

    if not os.path.isdir(TEST_DIR):
        write_log('No tests/ directory found.')
        sys.exit(1)

    # Run each python file in tests directory
    tests = sorted([f for f in os.listdir(TEST_DIR) if f.endswith('.py')])
    if not tests:
        write_log('No test files found in tests/')
        sys.exit(1)

    overall_success = True
    for t in tests:
        path = os.path.join(TEST_DIR, t)
        write_log('-'*40)
        write_log(f'Running test: {t}')
        try:
            env = os.environ.copy()
            # Ensure tests can import local packages
            existing = env.get('PYTHONPATH', '')
            env['PYTHONPATH'] = os.pathsep.join(filter(None, [ROOT, existing]))
            proc = subprocess.run([python_exe, path], capture_output=True, text=True, timeout=60, env=env)
            write_log(f'Exit code: {proc.returncode}')
            write_log('--- stdout ---')
            write_log(proc.stdout.strip())
            write_log('--- stderr ---')
            write_log(proc.stderr.strip())
            if proc.returncode != 0:
                overall_success = False
        except Exception as e:
            write_log(f'Error running {t}: {e}')
            overall_success = False

    end = datetime.utcnow().isoformat() + 'Z'
    write_log(f'End test run: {end}')
    write_log(f'Overall success: {overall_success}')
    write_log('='*80)

    # Append environment info to README.md
    try:
        readme = os.path.join(ROOT, 'README.md')
        env_name = os.path.basename(os.path.abspath('.venv'))
        env_path = os.path.abspath('.venv')
        with open(readme, 'a', encoding='utf-8') as f:
            f.write(f"\nEnvironment: {env_name}\nPath: {env_path}\nPython: {py_ver}\nPip: {pip_ver}\n")
    except Exception:
        pass

    # Exit with appropriate code
    sys.exit(0 if overall_success else 2)
