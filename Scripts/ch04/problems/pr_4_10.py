"""Problem 4.10.

The first-order decomposition of A is catalyzed by a dissolved catalyst C. The observed rate
constants at four catalyst concentrations are given in the table. Determine the rate constants of
the uncatalyzed and of the catalyzed reaction, Eq. (4.38).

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

P = {'P10': {"kobs": [0.012, 0.0297, 0.0477, 0.064]}}   # data of the problem statement
Cc = np.array([0, 1, 2, 3.]); kobs = np.array(P['P10']['kobs'])
b, se, cov, dof, R2 = mreg(np.c_[np.ones(4), Cc], kobs); tq = stats.t.ppf(0.975, dof)
res['P10'] = dict(b=b.tolist(), ci=(tq * se).tolist(), R2=R2)
for a, v in res.items():
    print(a, v)
