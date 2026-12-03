"""Problem 4.4.

The initial rates of the reaction A + B → products are measured at 25 °C (see the table). Determine
the orders with respect to A and B and the rate constant by multiple linear regression, with their
confidence intervals.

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

P = {'P4': {"r0": [0.014, 0.0282, 0.0554, 0.0388, 0.0566, 0.1149]}}   # data of the problem statement
CA0s = np.array([0.5, 1, 2, 1, 1, 2]); CB0s = np.array([0.5, .5, .5, 1, 2, 2]); r0 = np.array(P['P4']['r0'])
b, se, cov, dof, R2 = mreg(np.c_[np.ones(6), np.log(CA0s), np.log(CB0s)], np.log(r0)); tq = stats.t.ppf(0.975, dof)
res['P4'] = dict(b=b.tolist(), ci=(tq * se).tolist(), k=np.exp(b[0]), kfac=np.exp(tq * se[0]), dof=dof, t=tq, R2=R2,
                 kfix=np.exp(np.mean(np.log(r0) - np.log(CA0s) - 0.5 * np.log(CB0s))))
for a, v in res.items():
    print(a, v)
