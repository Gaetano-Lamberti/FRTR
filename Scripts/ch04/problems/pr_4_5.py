"""Problem 4.5.

The liquid-phase isomerization A ⇌ R is followed at constant volume, starting from pure A (CA0=1.00
mol L−1); the measured concentrations are given in the table. Assuming that the last value is the
equilibrium concentration, determine kf, kb and KC.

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

P = {'P5': {"t": [0.0, 2.0, 5.0, 10.0, 15.0, 20.0, 30.0, 45.0, 60.0], "CA": [1.0, 0.872, 0.727, 0.556, 0.453, 0.39, 0.332, 0.312, 0.3]}}   # data of the problem statement
t5 = np.array(P['P5']['t']); CA = np.array(P['P5']['CA']); xe = 0.7; f = (1 - CA) / xe; m = f < 0.95
G = -np.log(1 - f[:-1]); ks, sek, R2 = reg0(t5[m][1:], -np.log(1 - f[m][1:])); Kc = 0.7 / 0.3
res['P5'] = dict(f=f.round(3).tolist(), G=G.round(3).tolist(), used=t5[m].tolist(), ks=ks, se=sek, R2=R2, Kc=Kc, kf=ks * Kc / (1 + Kc), kb=ks / (1 + Kc))
fig, ax = plt.subplots(figsize=(2.8, 2.0))
ax.plot(t5[m], -np.log(1 - f[m]), 'ko', ms=4, mfc='white', label='used')
ax.plot(t5[~m][:-1], G[~m[:-1]], 'k^', ms=4, mfc='#bbbbbb', label='excluded')
tt = np.linspace(0, 47); ax.plot(tt, ks * tt, 'k-', lw=0.8)
ax.set_xlabel('$t$ (min)'); ax.set_ylabel(r'$-\ln(1-\xi/\xi_\mathrm{e})$'); ax.legend(frameon=False, fontsize=7.5, loc='upper left')
save(fig, 'fig_A4_5.png')
for a, v in res.items():
    print(a, v)
