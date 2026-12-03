"""Problem 4.2.

The gas-phase decomposition 2 A → R is studied at 600 K in a constant-volume reactor charged with
pure A at 2.00 bar. The total pressure is recorded during the experiment (see the table). Compute
ξ/V and CA at each time, and show that the reaction is of second order. Determine k (referred to
r=k CA2) in SI units, and the conversion at 60 min.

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

t = np.array([0, 5, 10, 20, 30, 45, 60.]); tt = np.linspace(0, 62)
P = {'P2': {"p": [2.0, 1.834, 1.715, 1.553, 1.455, 1.357, 1.292]}}   # data of the problem statement
p = np.array(P['P2']['p']); T = 600; CA0 = 2e5 / (R * T); xiV = (2e5 - p * 1e5) / (R * T); CA = CA0 - 2 * xiV
G2 = 0.5 * (1 / CA - 1 / CA0); G1 = np.log(CA0 / CA)
k2, se2, R22 = reg0(t[1:], G2[1:]); k1, se1, R21 = reg0(t[1:], G1[1:])
res['P2'] = dict(CA0=CA0, xiV=xiV.round(3).tolist(), CA=CA.round(2).tolist(), G2=(G2 * 1e3).round(3).tolist(), G1=G1.round(3).tolist(),
                 k2=k2, se2=se2, R22=R22, k1=k1, R21=R21, X60=1 - CA[-1] / CA0, k2s=k2 / 60)
fig, ax = plt.subplots(1, 2, figsize=(4.6, 1.9))
ax[0].plot(t, G1, 'ko', ms=4, mfc='white'); ax[0].plot(tt, k1 * tt, 'k-', lw=0.8)
ax[0].set_xlabel('$t$ (min)'); ax[0].set_ylabel(r'$\ln(C_\mathrm{A0}/C_\mathrm{A})$'); ax[0].set_title('(a) first order', fontsize=8.5)
ax[1].plot(t, G2 * 1e3, 'ks', ms=4, mfc='white'); ax[1].plot(tt, k2 * tt * 1e3, 'k-', lw=0.8)
ax[1].set_xlabel('$t$ (min)'); ax[1].set_ylabel(r'$G\times10^3$ (m$^3$ mol$^{-1}$)'); ax[1].set_title('(b) second order', fontsize=8.5)
fig.tight_layout(); save(fig, 'fig_A4_3.png')
for a, v in res.items():
    print(a, v)
