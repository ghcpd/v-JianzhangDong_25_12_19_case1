#!/usr/bin/env python3
"""auto_test.py
Creates a clean .venv, installs dependencies from requirements.txt, runs all test scripts in tests/, and writes logs to logs/test_run.log.
Also appends environment information to README.md (env name, absolute path, python/pip versions).
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
LOGS = ROOT / "logs"
LOG_FILE = LOGS / "test_run.log"
REQUIREMENTS = ROOT / "requirements.txt"
README = ROOT / "README.md"


def run(cmd, env=None, capture=False):
    if capture:
        return subprocess.run(cmd, shell=False, check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
    else:
        return subprocess.run(cmd, shell=False, check=True, env=env)


def venv_python():
    if os.name == "nt":
        return VENV / "Scripts" / "python.exe"
    else:
        return VENV / "bin" / "python"


def main():
    # Optional flag: --no-recreate will skip removing/creating the .venv and skip installing requirements.
    no_recreate = "--no-recreate" in sys.argv

    # Prepare logs directory and a safe log opener (fallback on permission error)
    LOGS.mkdir(parents=True, exist_ok=True)

    def open_log(mode='a'):
        try:
            return open(LOG_FILE, mode, encoding='utf-8')
        except PermissionError:
            fallback = LOGS / "test_run.log.fallback"
            print(f"Warning: cannot open {LOG_FILE!s} for writing (permission). Falling back to {fallback!s}")
            return open(fallback, mode, encoding='utf-8')

    if not no_recreate:
        # Clean existing venv
        if VENV.exists():
            print("Removing existing .venv...")
            shutil.rmtree(VENV)

        print("Creating virtual environment in .venv...")
        run([sys.executable, "-m", "venv", str(VENV)])

        py = venv_python()
        if not py.exists():
            print("Failed to create venv python at:", py)
            sys.exit(1)

        print("Upgrading pip and installing requirements...")
        run([str(py), "-m", "pip", "install", "--upgrade", "pip"]) 
        run([str(py), "-m", "pip", "install", "--prefer-binary", "-r", str(REQUIREMENTS)])
    else:
        print("--no-recreate specified: reusing existing .venv and attempting to complete dependency installation using venv python.")
        py = venv_python()
        if not py.exists():
            print("Error: .venv python not found at:", py)
            sys.exit(1)
        # Ensure logs dir exists before writing install output
        LOGS.mkdir(parents=True, exist_ok=True)
        print("Upgrading pip and installing requirements using existing venv python...")
        if os.environ.get('SKIP_INSTALL') == '1':
            print('SKIP_INSTALL=1: skipping pip install (use SKIP_INSTALL=0 or unset to attempt install).')
            with open_log() as fh:
                fh.write("SKIP_INSTALL=1: skipped pip install.\n")
        else:
            proc = run([str(py), "-m", "pip", "install", "--upgrade", "pip"], capture=True)
            with open_log() as fh:
                fh.write(proc.stdout.decode() if proc.stdout else "")
            proc = run([str(py), "-m", "pip", "install", "--prefer-binary", "-r", str(REQUIREMENTS)], capture=True)
        out = proc.stdout.decode() if proc.stdout else ""
        with open_log() as fh:
            fh.write(out)

        # Detect common Windows build/toolchain issues (Meson, vswhere) and write a helpful hint
        lower = out.lower()
        hint = None
        if 'could not find' in lower and 'vswhere.exe' in lower:
            hint = ('Pandas failed to build because MSVC build tools were not detected (vswhere.exe missing).\n'
                    'Remedies: 1) Install Microsoft Visual C++ Build Tools (with MSVC) and retry.\n'
                    '2) Use conda/miniconda and install packages from conda-forge. See environment.yml and README.md for instructions.')
        elif 'meson' in lower and 'error' in lower:
            hint = ('Meson build failed while building a dependency (likely requires system build toolchain).\n'
                    'Consider installing the Microsoft Build Tools on Windows or use conda for pre-built binaries.')
        elif 'metadata-generation-failed' in lower or 'error: subprocess-exited-with-error' in lower:
            hint = ('A package failed metadata/build preparation. See above output for details.\n'
                    'Try installing build tools (MSVC) or use conda to get binary packages.')

        if hint:
            with open_log() as fh:
                fh.write('\n*** INSTALL HINT: ' + hint + '\n')
            with open(LOGS / 'install_error_hint.txt', 'w', encoding='utf-8') as ef:
                ef.write(hint + '\n')
    with open_log() as fh:
        header = f"\n=== Test run: {datetime.utcnow().isoformat()} UTC ===\n"
        fh.write(header)

    # Run tests with PYTHONPATH set
    tests = sorted(ROOT.glob("tests/*.py"))
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT)
    results = []
    for t in tests:
        print(f"Running test: {t.name}")
        cmd = [str(py), str(t)]
        proc = run(cmd, env=env, capture=True)
        out = proc.stdout.decode() if proc.stdout else ""
        success = (proc.returncode == 0)
        results.append((t.name, success, out[:1000]))
        with open_log() as fh:
            fh.write(f"=== {t.name} ===\n")
            fh.write(out + "\n")

    # Write a concise summary file and append summary to the main log
    summary_lines = [f"Test summary ({datetime.utcnow().isoformat()} UTC):"]
    for name, ok, out in results:
        summary_lines.append(f"- {name}: {'OK' if ok else 'FAIL'}")

    with open(LOGS / 'last_run_summary.txt', 'w', encoding='utf-8') as sf:
        sf.write('\n'.join(summary_lines) + '\n')

    with open_log() as fh:
        fh.write('\n'.join(summary_lines) + '\n')

    # Append env info to README.md
    pinfo = subprocess.run([str(py), "--version"], capture_output=True, text=True)
    pipinfo = subprocess.run([str(py), "-m", "pip", "--version"], capture_output=True, text=True)
    env_info = f"\nEnvironment: .venv\nPath: {VENV.resolve()}\nPython: {pinfo.stdout.strip()}\nPip: {pipinfo.stdout.strip()}\n"

    with open(README, "a", encoding="utf-8") as fh:
        fh.write('\n' + env_info + '\n')

    print("Test run complete. Logs: ", LOG_FILE)


if __name__ == "__main__":
    main()
