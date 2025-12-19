#!/usr/bin/env python3
import subprocess
from pathlib import Path
import sys
import os
ROOT = Path(__file__).parent
venv_py = ROOT / '.venv' / ('Scripts' if sys.platform == 'win32' else 'bin') / ('python.exe' if sys.platform == 'win32' else 'python')
if not venv_py.exists():
    venv_py = Path(sys.executable)
logs = ROOT / 'logs'
logs.mkdir(exist_ok=True)
log = logs / 'test_run.log'
with open(log, 'w', encoding='utf-8') as fh:
    fh.write('Test run (quick):\n')
    fh.write('Interpreter: ' + subprocess.run([str(venv_py), '--version'], stdout=subprocess.PIPE).stdout.decode())
    fh.write('\n')
    for t in sorted((ROOT / 'tests').glob('*.py')):
        fh.write('--- Running %s ---\n' % t.name)
        env = dict(**os.environ)
        env['PYTHONPATH'] = str(ROOT)
        try:
            out = subprocess.run([str(venv_py), str(t)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True, env=env)
            fh.write(out.stdout.decode())
        except subprocess.CalledProcessError as e:
            fh.write(e.stdout.decode() if e.stdout else f'Test {t.name} failed with exit {e.returncode}\n')
print('Wrote quick log to', log)
