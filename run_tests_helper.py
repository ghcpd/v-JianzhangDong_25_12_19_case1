import runpy
import traceback
from pathlib import Path

LOG = Path('logs/test_run.log')
LOG.parent.mkdir(parents=True, exist_ok=True)
with LOG.open('a', encoding='utf-8') as log:
    tests = ['tests/case_1.py', 'tests/case_2.py', 'tests/case_3.py']
    for t in tests:
        log.write(f'=== Running {t} ===\n')
        try:
            runpy.run_path(t, run_name='__main__')
            log.write('SUCCESS\n')
        except Exception:
            log.write('ERROR:\n')
            traceback.print_exc(file=log)
