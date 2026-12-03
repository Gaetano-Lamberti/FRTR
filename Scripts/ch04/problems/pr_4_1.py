"""Problem 4.1.

The gas-phase reaction A → 2 R is carried out at 500 K and 1 bar in a variable-volume batch reactor,
with a feed containing 50% A and 50% inert. The volume is recorded during the experiment (see the
table). Compute ξ/n0 and XA, test first- and second-order rate laws by the integral method, and
determine the rate constant.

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

P = {'P1': {"t": [0.0, 5.0, 10.0, 20.0, 30.0, 45.0, 60.0], "VV": [1.0, 1.11, 1.195, 1.316, 1.39, 1.447, 1.476], "X": [0.0, 0.22, 0.39, 0.632, 0.78, 0.894, 0.952]}}   # data of the problem statement
t = np.array(P['P1']['t']); VV = np.array(P['P1']['VV']); xi = VV - 1; X = 2 * xi
CA0 = 0.5e5 / (R * 500); eps = 0.5
G1 = -np.log(1 - X); G2 = ((1 + eps) * X / (1 - X) + eps * np.log(1 - X)) / CA0
k1, se1, R21 = reg0(t[1:], G1[1:]); k2, se2, R22 = reg0(t[1:], G2[1:])
res['P1'] = dict(CA0=CA0, xi=xi.round(3).tolist(), X=X.round(3).tolist(), G1=G1.round(3).tolist(), G2=G2.round(4).tolist(),
                 k1=k1, se1=se1, R21=R21, k2=k2, R22=R22)
fig, ax = plt.subplots(1, 2, figsize=(4.6, 1.9))
ax[0].plot(t, G1, 'ko', ms=4, mfc='white'); tt = np.linspace(0, 62); ax[0].plot(tt, k1 * tt, 'k-', lw=0.8)
ax[0].set_xlabel('$t$ (min)'); ax[0].set_ylabel(r'$-\ln(1-X_\mathrm{A})$'); ax[0].set_title('(a) first order', fontsize=8.5)
ax[1].plot(t, G2, 'ks', ms=4, mfc='white'); ax[1].plot(tt, k2 * tt, 'k--', lw=0.8)
ax[1].set_xlabel('$t$ (min)'); ax[1].set_ylabel(r'$G$ (m$^3$ mol$^{-1}$)'); ax[1].set_title('(b) second order', fontsize=8.5)
fig.tight_layout(); save(fig, 'fig_A4_2.png')
for a, v in res.items():
    print(a, v)
