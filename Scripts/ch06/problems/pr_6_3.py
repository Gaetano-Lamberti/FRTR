"""Problem 6.3.

For the parallel reactions A + B → R, r1=k1CACB0.5, and A + B → S, r2=k2CA0.5CB1.5, choose the
contacting pattern that maximizes the fractional yield of R, and sketch the reactor.

From Reactions to Reactors, Chapter 6; the solution is in Appendix A4.
Writes fig_A4_13.png (Figure A4.13) in this folder.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize_scalar, fsolve
import numpy as np, json
from scipy.integrate import solve_ivp, quad
from scipy.optimize import fsolve, minimize_scalar

print('Problem 6.3 is a discussion: the solution is in Appendix A4; this script draws the figure of the solution.')

# ---- details of the written solution and Figure A4.13
res = {}
# P3 sketch: (a) semibatch, (b) PFR with side feeds
fig, axs = plt.subplots(1, 2, figsize=(4.6, 1.7))
for ax in axs: ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis('off')
def arrow(ax, x0, y0, x1, y1, c=INK): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=9, lw=1.0, color=c))
ax = axs[0]; ax.plot([3, 3, 7, 7], [4.6, 0.8, 0.8, 4.6], color=INK, lw=1.0); ax.add_patch(Rectangle((3, 0.8), 4, 2.8, fc=FILL, ec='none'))
ax.plot([5, 5], [5.2, 1.6], color=INK, lw=1.0); ax.add_patch(Ellipse((4.4, 1.5), 1.1, 0.35, fc=MUTED, ec=MUTED)); ax.add_patch(Ellipse((5.6, 1.5), 1.1, 0.35, fc=MUTED, ec=MUTED))
arrow(ax, 8.6, 5.4, 6.4, 3.9); ax.text(8.7, 5.4, 'B, slowly', fontsize=8, va='center'); ax.text(5, 2.4, 'charge of A', ha='center', fontsize=8)
ax.text(5, 0.0, '(a) semibatch', ha='center', fontsize=8.5)
ax = axs[1]; ax.add_patch(Rectangle((1.5, 2.2), 7, 1.6, fc=FILL, ec=INK, lw=1.0)); arrow(ax, 0.1, 3.0, 1.4, 3.0); arrow(ax, 8.6, 3.0, 9.9, 3.0)
ax.text(0.2, 3.5, 'A', fontsize=8)
for x in (2.7, 4.3, 5.9, 7.5): arrow(ax, x, 5.0, x, 3.9, MUTED)
ax.text(5.1, 5.4, 'B (side feeds)', ha='center', fontsize=8); ax.text(5, 0.0, '(b) PFR with distributed feed of B', ha='center', fontsize=8.5)
save(fig, 'fig_A4_13.png')
for a, v in res.items():
    print(a, v)
