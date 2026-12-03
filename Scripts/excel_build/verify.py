"""Recalculate the workbooks with LibreOffice and compare the checked cells with the Python values.

    python verify.py               all the workbooks listed in checks.json
    python verify.py ch05          only chapter 5
Needs LibreOffice (soffice) on the PATH."""
import os, sys, json, subprocess, tempfile, shutil, re
from openpyxl import load_workbook
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
checks = json.load(open(os.path.join(HERE, 'checks.json')))
sel = [k for k in checks if not sys.argv[1:] or any(k.startswith(a) for a in sys.argv[1:])]
tmp = tempfile.mkdtemp()
for i in range(0, len(sel), 40):
    subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', tmp] + [os.path.join(ROOT, k) for k in sel[i:i + 40]],
                   capture_output=True, timeout=900)
bad = 0
for k in sel:
    p = os.path.join(tmp, os.path.basename(k))
    if not os.path.exists(p):
        print('%-32s NOT RECALCULATED' % k); bad += 1; continue
    wb = load_workbook(p, data_only=True); errs = []
    for ws in wb.worksheets:                  # Excel errors anywhere
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and re.match(r'#(VALUE|DIV/0|NAME|REF|NUM|N/A)', c.value):
                    errs.append('%s!%s %s' % (ws.title, c.coordinate, c.value))
    out = []
    for n, (v, tol) in checks[k].items():
        if '!' in n:
            sh, ce = n.split('!'); x = wb[sh.strip("'")][ce.replace('$', '')].value
        else:
            dn = wb.defined_names[n]; sh, ce = list(dn.destinations)[0]; x = wb[sh][ce.replace('$', '')].value
        ok = isinstance(x, (int, float)) and (abs(x) <= (1e-6 if tol == 1e-3 else tol) if v == 0 else abs(x - v) <= tol * abs(v))
        if not ok: out.append('%s = %s (Python %g)' % (n, x, v))
    bad += bool(out or errs)
    print('%-32s %s %s' % (k, 'ok ' if not (out or errs) else 'ERR', '; '.join(out + errs[:5])))
shutil.rmtree(tmp)
print('%d workbooks, %d with problems' % (len(sel), bad))
