"""Problem 4.9.

The autocatalytic reaction A + R → 2 R, with k = 0.50 L mol−1 min−1, is carried out batchwise with
CA0 = 1.00 and CR0 = 0.01 mol L−1. Compute the initial and the maximum rate, the time at which the
rate is maximum and the time needed for 99% conversion of A. Plot r versus CA, and explain why a
plug-flow reactor fed with pure A would not work.

From Reactions to Reactors, Chapter 4; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy import stats
import json

res = {}
def reg0(x, y):  # through the origin
    b = (x @ y) / (x @ x); e = y - b * x; s2 = e @ e / (len(x) - 1); se = np.sqrt(s2 / (x @ x))
    R2 = 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean())); return b, se, R2
def mreg(X, y):
    b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b; dof = len(y) - X.shape[1]; s2 = e @ e / dof
    cov = s2 * np.linalg.inv(X.T @ X); return b, np.sqrt(np.diag(cov)), cov, dof, 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))


k = 0.5; C0 = 1.01; ca = np.linspace(0, 1, 201); r = k * ca * (C0 - ca)
fig, ax = plt.subplots(figsize=(2.8, 2.0))
ax.plot(ca, r, 'k-', lw=1); ax.plot([1.0], [k * 1 * 0.01], 'ko', ms=4, mfc='white'); ax.plot([C0 / 2], [k * C0**2 / 4], 'ko', ms=4)
ax.annotate('feed', (1.0, 0.005), (0.78, 0.03), fontsize=7.5, arrowprops=dict(arrowstyle='-', lw=0.5, color=MUTED))
ax.annotate('maximum', (C0 / 2, k * C0**2 / 4), (0.58, 0.075), fontsize=7.5, arrowprops=dict(arrowstyle='-', lw=0.5, color=MUTED))
ax.set_xlabel(r'$C_\mathrm{A}$ (mol L$^{-1}$)'); ax.set_ylabel(r'$r$ (mol L$^{-1}$ min$^{-1}$)'); ax.set_xlim(1.05, -0.02)
save(fig, 'fig_A4_7.png')
for a, v in res.items():
    print(a, v)
