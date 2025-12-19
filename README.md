# Project environment & testing helper

This workspace contains generated artifacts to standardize dependency management, reproducible environment setup, and automated test execution.

## Generated files ✅
- `requirements_backup.txt` — backup of the original requirements.
- `requirements.txt` — updated and pinned dependency list.
- `report.json` — a simplified report describing updated packages and reasons.
- `.gitignore` — ignores `.venv/`, `logs/`, and common build caches.
- `Dockerfile` — container image to replicate the environment on Linux.
- `setup.sh` — shell script (Linux/macOS) to create `.venv` and install dependencies.
- `run_test.sh` — shell script (Linux/macOS) to run tests and write logs.
- `run_test.bat` — batch script (Windows) to run tests and write logs.
- `auto_test.py` — automation script that creates `.venv`, installs deps, runs tests, writes logs, and appends env info to this `README.md`.
- `logs/test_run.log` — test run output (created when tests are executed).

## Setup instructions 🔧
Linux/macOS:
1. Ensure Python 3.14 (or compatible) is installed.
2. Make `setup.sh` executable: `chmod +x setup.sh`.
3. Run: `./setup.sh` to create a clean `.venv` and install dependencies.

Windows (PowerShell):
1. Ensure Python 3.14 is on PATH.
2. Run: `python -m venv .venv` then:
   `.\.venv\Scripts\python.exe -m pip install --upgrade pip`
   `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`

Using Docker:
1. Build: `docker build -t project-env .`
2. Run: `docker run --rm project-env`

Windows-specific note ⚠️
- On Windows, building heavy scientific packages with pip (e.g., `pandas`, `scipy`) may require Microsoft Visual C++ Build Tools (MSVC) which include `vswhere.exe`.
- If you encounter a pandas build error mentioning Meson or `vswhere.exe`, prefer creating a conda environment which provides pre-built binaries:
  - Install Miniconda/Anaconda
  - Run `create_conda_env.bat` and `conda activate project-env` (or use `create_conda_env.sh` on WSL/macOS)
- Alternatively, install "Visual Studio Build Tools" (C++ workload) and re-run `./setup.sh` or `python auto_test.py`.

## Running tests 🧪
- Linux/macOS: `./run_test.sh` (writes to `logs/test_run.log`).
- Windows: `run_test.bat` (writes to `logs\test_run.log`).
- Programmatic: `python auto_test.py` — this will create a clean `.venv`, install requirements, run the tests inside `.venv`, append env info to this `README.md`, and write logs to `logs/test_run.log`.

## Using `auto_test.py` (recommended) ⚙️
1. From the project root run: `python auto_test.py`.
2. The script will remove any existing `.venv`, create a new one, install packages from `requirements.txt`, run all `tests/*.py`, append the environment name/path and Python/pip versions to this `README.md`, and write full output to `logs/test_run.log`.

## Checking logs 📋
- Test output is appended to `logs/test_run.log`. Open it to review individual test outputs and timestamps.

---

_Last update: automated changes applied to dependencies and test tooling._

Environment: .venv
Path: D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv
Python: Python 3.14.0
Pip: pip 25.3


Environment: .venv
Path: D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv\Lib\site-packages\pip (python 3.14)



Environment: .venv
Path: D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv\Lib\site-packages\pip (python 3.14)



Environment: .venv
Path: D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv\Lib\site-packages\pip (python 3.14)



Environment: .venv
Path: D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv\Lib\site-packages\pip (python 3.14)



Environment: .venv
Path: D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv\Lib\site-packages\pip (python 3.14)



Environment: .venv
Path: D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv\Lib\site-packages\pip (python 3.14)



Environment: .venv
Path: D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_19_case1\oswe-mini-prime-new\v-JianzhangDong_25_12_19_case1\.venv\Lib\site-packages\pip (python 3.14)

