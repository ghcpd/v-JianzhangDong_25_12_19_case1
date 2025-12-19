#!/usr/bin/env python3
"""
auto_test.py
- Creates a fresh .venv (removes existing one)
- Installs requirements from requirements.txt into .venv
- Runs all Python scripts in tests/ using the .venv interpreter
- Writes combined output to logs/test_run.log
- Appends environment info (name, path, python/pip versions) to README.md
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
VENV = ROOT / ".venv"
LOGS = ROOT / "logs"
LOGS.mkdir(exist_ok=True)
LOG = LOGS / "test_run.log"

def run(cmd, capture=False, check=False):
    if capture:
        return subprocess.run(cmd, shell=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=check)
    return subprocess.run(cmd, shell=False, check=check)

def main():
    # If running from inside the same .venv, do not remove/recreate; use existing interpreter to run tests.
    running_from_venv = False
    try:
        exe_path = Path(sys.executable).resolve()
        if VENV.exists() and (exe_path.parent.name in ("Scripts", "bin")) and exe_path.parent.parent == VENV:
            running_from_venv = True
    except Exception:
        running_from_venv = False

    if running_from_venv:
        print("Detected running interpreter inside .venv; will NOT recreate env. Using existing .venv.")
        vpy = Path(sys.executable)
    else:
        # Ensure fresh environment
        if VENV.exists():
            print("Removing existing .venv/ ...")
            shutil.rmtree(VENV)
        print("Creating .venv/ ...")
        run([sys.executable, "-m", "venv", str(VENV)], check=True)

        # Determine venv python
        if os.name == "nt":
            vpy = VENV / "Scripts" / "python.exe"
        else:
            vpy = VENV / "bin" / "python"

    # Upgrade pip and install requirements (try to avoid long hangs)
    print("Upgrading pip and (conditionally) installing requirements into .venv/")
    try:
        run([str(vpy), "-m", "pip", "install", "--upgrade", "pip"], check=True)
    except Exception:
        print("Warning: pip upgrade failed or was blocked; continuing")

    # Only attempt a blocking install if key packages are missing; use a timeout to avoid indefinite hangs
    need_install = False
    try:
        # quick check: is pandas importable in this interpreter?
        check_proc = subprocess.run([str(vpy), "-c", "import pandas"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if check_proc.returncode != 0:
            need_install = True
    except Exception:
        need_install = True

    if need_install:
        print("Key packages missing; attempting pip install with timeout (120s)")
        try:
            # use a real subprocess.run with timeout to avoid indefinite hangs
            subprocess.run([str(vpy), "-m", "pip", "install", "-r", "requirements.txt"], check=True, timeout=120)
        except subprocess.TimeoutExpired:
            print("pip install timed out; proceeding to run tests with current environment")
        except subprocess.CalledProcessError:
            print("pip install failed; proceeding to run tests with current environment")
    else:
        print("Key packages already available; skipping pip install")

    # Run tests
    with open(LOG, "w", encoding="utf-8") as fh:
        fh.write(f"Test run: {subprocess.run(['date' if os.name != 'nt' else 'echo %DATE% %TIME%'], shell=True, stdout=subprocess.PIPE).stdout.decode()}\n")
        ver = subprocess.run([str(vpy), "--version"], stdout=subprocess.PIPE)
        fh.write("Interpreter: " + ver.stdout.decode())
        pipv = subprocess.run([str(vpy), "-m", "pip", "--version"], stdout=subprocess.PIPE)
        fh.write("\nPip: " + pipv.stdout.decode() + "\n\n")

        for t in sorted((ROOT / "tests").glob("*.py")):
            fh.write(f"--- Running {t.name} ---\n")
            # Ensure the project root is on PYTHONPATH so imports like `from app...` work
            env = os.environ.copy()
            env["PYTHONPATH"] = str(ROOT)
            try:
                out = subprocess.run([str(vpy), str(t)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True, env=env)
                fh.write(out.stdout.decode() + "\n")
            except subprocess.CalledProcessError as e:
                fh.write(e.stdout.decode() if e.stdout else f"Test {t.name} failed with exit {e.returncode}\n")

    print(f"Tests finished. See {LOG}")

    # Append environment info to README.md
    readme = ROOT / "README.md"
    info = f"\nEnvironment: .venv\nPath: {ROOT}\nPython: {ver.stdout.decode().strip()}\nPip: {pipv.stdout.decode().strip()}\n"
    with open(readme, "a", encoding="utf-8") as r:
        r.write(info)
    print("Appended environment info to README.md")

if __name__ == '__main__':
    main()
