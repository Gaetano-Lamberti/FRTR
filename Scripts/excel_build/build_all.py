"""Rebuild all the Excel workbooks and verify them against the Python results.

    python build_all.py            build everything, then run verify.py (needs LibreOffice)
    python build_all.py --nocheck  build only

The workbooks are written to chNN/excel/; checks.json collects, for every workbook, the cells that must
match the Python solution. Case 8.1 (case_8_1.xlsx) was built separately and is not rebuilt here."""
import os, sys, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = ['build_ch01.py', 'build_ch02.py', 'build_ch03.py', 'build_ch04a.py', 'build_ch04b.py', 'build_ch04c.py',
           'build_ch05.py', 'build_ch06.py', 'build_ch07.py', 'build_ch08a.py', 'build_ch08b.py', 'build_ch08c.py', 'build_ch08d.py', 'build_chA3.py']
if os.path.exists(os.path.join(HERE, 'checks.json')):
    os.remove(os.path.join(HERE, 'checks.json'))
for f in SCRIPTS:
    t0 = time.time()
    subprocess.run([sys.executable, f], cwd=HERE, check=True)
    print('   %s: %.0f s' % (f, time.time() - t0))
if '--nocheck' not in sys.argv:
    subprocess.run([sys.executable, 'verify.py'], cwd=HERE)
