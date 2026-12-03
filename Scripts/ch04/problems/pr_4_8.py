"""Problem 4.8.

The rate constant of a first-order reaction is measured at four temperatures (see the table).
Determine Ea and k0 by linear regression of the Arrhenius plot, with their confidence intervals and
their correlation coefficient. Repeat the regression with Eq. (4.47) and Tref = 315 K, and discuss
the results.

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

P = {'P8': {"k": [0.000226, 0.00063, 0.00155, 0.00362]}}   # data of the problem statement
T8 = np.array([300, 310, 320, 330.]); k8 = np.array(P['P8']['k']); y = np.log(k8)
b, se, cov, dof, R2 = mreg(np.c_[np.ones(4), 1 / T8], y); tq = stats.t.ppf(0.975, dof); corr = cov[0, 1] / np.sqrt(cov[0, 0] * cov[1, 1])
br, ser, covr, _, _ = mreg(np.c_[np.ones(4), 1 / T8 - 1 / 315], y); corrr = covr[0, 1] / np.sqrt(covr[0, 0] * covr[1, 1])
res['P8'] = dict(Ea=-b[1] * R, ciEa=tq * se[1] * R, seEa=se[1] * R, lnk0=b[0], cilnk0=tq * se[0], k0=np.exp(b[0]), k0fac=np.exp(tq * se[0]),
                 corr=corr, kref=np.exp(br[0]), kreffac=np.exp(tq * ser[0]), kref_pct=(np.exp(tq * ser[0]) - 1) * 100, corrr=corrr, t=tq, R2=R2)
fig, ax = plt.subplots(figsize=(2.8, 2.0))
ax.plot(1000 / T8, y, 'ko', ms=4, mfc='white'); xx = np.linspace(1000 / 335, 1000 / 296)
ax.plot(xx, b[0] + b[1] * xx / 1000, 'k-', lw=0.8); ax.set_xlabel(r'$1000/T$ (K$^{-1}$)'); ax.set_ylabel(r'$\ln k$ ($k$ in min$^{-1}$)')
save(fig, 'fig_A4_6.png')
for a, v in res.items():
    print(a, v)
