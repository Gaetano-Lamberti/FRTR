"""Problem 5.5.

Show that, for a zero-order reaction, the CSTR and the PFR have the same volume for any conversion
below 1, and explain the result with the Levenspiel plot.

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
Writes fig_A4_10.png (Figure A4.10) in this folder.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

print('Problem 5.5 is a demonstration: the solution is in Appendix A4; this script draws the figure of the solution.')

# ---- details of the written solution and Figure A4.10
res = {}
# P5 figure
fig, ax = plt.subplots(figsize=(2.9, 1.9)); ax.fill_between([0, 0.8], 0, 1, color='#dddddd'); ax.plot([0, 1], [1, 1], 'k-', lw=1)
ax.plot([0.8, 0.8], [0, 1], 'k--', lw=0.8); ax.set_xlim(0, 1); ax.set_ylim(0, 1.4); ax.set_xlabel('$X_\\mathrm{A}$'); ax.set_ylabel('$1/(-r_\\mathrm{A})$ (relative)')
ax.text(0.4, 0.5, 'PFR area = CSTR rectangle', ha='center', fontsize=7.5); save(fig, 'fig_A4_10.png')
for a, v in res.items():
    print(a, v)
