#!/usr/bin/env python3
"""Run every script of the repository and write a report.

    python run_all.py                 all chapters
    python run_all.py 3 5             only chapters 3 and 5 (A3: the Numerical Methods appendix)
    python run_all.py --figures       only the figure scripts (also: --examples, --problems)

Each script runs in its own folder, as a separate Python process. Figures are written next to their
script; the printed output of every script is saved in results/chNN/<script>.txt (these are the
reference values for the Excel versions), and run_report.md lists what ran, how long it took and
what failed. Files whose name starts with '_' are helper modules and are not run.
"""
import os, sys, glob, subprocess, time

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = ('figures', 'examples', 'problems')


def main():
    args = sys.argv[1:]
    kinds = [k for k in KINDS if '--' + k in args] or list(KINDS)
    chapters = [a.upper().lstrip('0') for a in args if not a.startswith('--')]   # 5, 7, A3
    rows, fails = [], 0
    t_all = time.time()
    for d in sorted(glob.glob(os.path.join(HERE, 'ch[0-9][0-9]'))) + sorted(glob.glob(os.path.join(HERE, 'chA[0-9]'))):
        ch = os.path.basename(d)[2:].lstrip('0')         # '5', 'A3'
        if chapters and ch not in chapters:
            continue
        for kind in kinds:
            for f in sorted(glob.glob(os.path.join(d, kind, '*.py')), key=natural):
                if os.path.basename(f).startswith('_'):
                    continue                      # helper modules (chapter 8), imported by the scripts
                t0 = time.time()
                p = subprocess.run([sys.executable, os.path.basename(f)], cwd=os.path.dirname(f),
                                   capture_output=True, text=True, timeout=1800)
                dt = time.time() - t0
                out = os.path.join(HERE, 'results', os.path.basename(d), os.path.splitext(os.path.basename(f))[0] + '.txt')
                os.makedirs(os.path.dirname(out), exist_ok=True)
                with open(out, 'w', encoding='utf-8') as fh:
                    fh.write(p.stdout + (('\n--- stderr ---\n' + p.stderr) if p.returncode else ''))
                ok = p.returncode == 0
                fails += not ok
                rel = os.path.relpath(f, HERE).replace(os.sep, '/')
                rows.append((rel, 'ok' if ok else 'ERROR', dt, '' if ok else p.stderr.strip().splitlines()[-1][:120]))
                print('%-45s %-5s %6.1f s %s' % (rel, rows[-1][1], dt, rows[-1][3]))
    with open(os.path.join(HERE, 'run_report.md'), 'w', encoding='utf-8') as fh:
        fh.write('# run_all.py report\n\n%d scripts, %d errors, %.0f s\n\n| script | result | time (s) | error |\n|---|---|---|---|\n'
                 % (len(rows), fails, time.time() - t_all))
        for r in rows:
            fh.write('| %s | %s | %.1f | %s |\n' % r)
    print('\n%d scripts, %d errors; report in run_report.md' % (len(rows), fails))
    sys.exit(1 if fails else 0)


def natural(path):
    """fig_4_10 after fig_4_9"""
    import re
    return [int(s) if s.isdigit() else s for s in re.split(r'(\d+)', os.path.basename(path))]


if __name__ == '__main__':
    main()
