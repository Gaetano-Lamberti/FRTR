"""Problem 4.11.

Using the rate constants and the standard errors of Example 4.21, repeat the two-step method with a
weighted linear regression of lnk on 1/T, with weights w=k/sk2. Compare the result with those of the
unweighted two-step method and of the one-step method.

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

# two-step rate constants of Example 4.21 and their standard errors
Ts = np.array([310, 320, 330, 340, 350.]); t21 = np.array([0, 2, 5, 10, 15, 20, 30, 45, 60.])
C21 = np.array([[1, .981, .970, .939, .872, .898, .774, .707, .634], [1, .971, .936, .834, .772, .689, .577, .390, .349],
                [1, .902, .752, .592, .446, .354, .205, .070, .057], [1, .757, .532, .296, .176, .034, .049, .006, .007],
                [1, .550, .224, .057, .010, .027, .000, .000, .004]])
kk, sk = [], []
for c in C21:
    m = c[1:] > 0.05; kx, sx, _ = fit0(t21[1:][m], -np.log(c[1:][m])); kk.append(kx); sk.append(sx)   # t = 0 is not a measurement
kk, sk = np.array(kk), np.array(sk)
w = (kk / sk)**2; Xw = np.c_[np.ones(5), 1 / Ts]; Wm = np.diag(w); y = np.log(kk)
bw = np.linalg.solve(Xw.T @ Wm @ Xw, Xw.T @ Wm @ y); cova = np.linalg.inv(Xw.T @ Wm @ Xw)
e = y - Xw @ bw; chi2 = e @ Wm @ e; s2 = chi2 / 3
res['P11'] = dict(k=kk.round(5).tolist(), relse=(sk / kk * 100).round(1).tolist(), w=w.round(0).tolist(), Ea=-bw[1] * R,
                  seA=np.sqrt(cova[1, 1]) * R, seS=np.sqrt(s2 * cova[1, 1]) * R, chi2=chi2, t=stats.t.ppf(0.975, 3))
for a, v in res.items():
    print(a, v)
