#!/usr/bin/env python3
"""Analyze logs/install_output.txt for known build failures and write a human-friendly hint."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'logs' / 'install_output.txt'
outp = Path(__file__).resolve().parents[1] / 'logs' / 'install_error_hint.txt'
mainlog = Path(__file__).resolve().parents[1] / 'logs' / 'test_run.log'
if not p.exists():
    print('no install log')
    raise SystemExit(1)
try:
    text = p.read_text(encoding='utf-8')
except UnicodeDecodeError:
    text = p.read_text(encoding='latin-1')
lower = text.lower()
hint = None
if 'vswhere.exe' in lower or 'visual studio' in lower or 'msvc' in lower:
    hint = ('Pandas failed to build because Microsoft Visual C++ Build Tools (MSVC) were not detected.\n'
            'Remedies:\n'
            '1) Install Visual Studio Build Tools (C++ workload) and re-run: python auto_test.py\n'
            '2) Prefer using conda/miniconda: run create_conda_env.bat (Windows) or create_conda_env.sh and activate `project-env` (recommended)\n')
elif 'meson' in lower:
    hint = ('Meson build error: a C extension build failed. Install system C build tools or use conda to get pre-built binaries.\n')
elif 'metadata-generation-failed' in lower or 'subprocess-exited-with-error' in lower:
    hint = ('A package failed during metadata generation/build. See install_output.txt for details; installing system build tools or using conda is recommended.\n')

if hint:
    outp.write_text(hint, encoding='utf-8')
    with mainlog.open('a', encoding='utf-8') as fh:
        fh.write('\n*** INSTALL HINT detected by analyze_install_log.py:\n')
        fh.write(hint + '\n')
    print('Wrote hint to', outp)
else:
    print('No known hints found in install log')
