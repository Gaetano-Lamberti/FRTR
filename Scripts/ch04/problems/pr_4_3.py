"""Problem 4.3.

Show that, for a reaction of order n≠1 in a single reactant at constant volume, the half-life is
proportional to CA01-n. The half-lives measured at four initial concentrations, 0.25, 0.50, 1.0 and
2.0 mol L−1, are 64, 45, 32 and 23 min. Determine the order and the rate constant.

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


C3 = np.array([0.25, 0.5, 1, 2.]); th = np.array([64, 45, 32, 23.])
b, se, cov, dof, R2 = mreg(np.c_[np.ones(4), np.log(C3)], np.log(th)); tq = stats.t.ppf(0.975, dof)
n = 1 - b[1]; kk = (np.sqrt(2) - 1) / (0.5 * th * C3**0.5)
res['P3'] = dict(slope=b[1], ci=tq * se[1], n=n, kpts=kk.round(4).tolist(), k=kk.mean(), R2=R2)
fig, ax = plt.subplots(figsize=(2.8, 2.0))
ax.loglog(C3, th, 'ko', ms=4, mfc='white'); cc = np.linspace(0.2, 2.4); ax.loglog(cc, np.exp(b[0]) * cc**b[1], 'k-', lw=0.8)
ax.set_xlabel(r'$C_\mathrm{A0}$ (mol L$^{-1}$)'); ax.set_ylabel(r'$t_{1/2}$ (min)')
from matplotlib.ticker import FixedLocator, NullFormatter, FormatStrFormatter
ax.xaxis.set_major_locator(FixedLocator([0.25, 0.5, 1, 2])); ax.yaxis.set_major_locator(FixedLocator([20, 30, 40, 50, 60, 70]))
for a_ in (ax.xaxis, ax.yaxis): a_.set_minor_formatter(NullFormatter())
ax.xaxis.set_major_formatter(FormatStrFormatter('%g')); ax.yaxis.set_major_formatter(FormatStrFormatter('%g'))
ax.text(0.9, 50, f'slope = {b[1]:.3f}', fontsize=8, color=INK); save(fig, 'fig_A4_4.png')
for a, v in res.items():
    print(a, v)
