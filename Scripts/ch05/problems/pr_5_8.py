"""Problem 5.8.

Repeat Example 5.6 for 95% conversion. How do the volumes of the CSTR + PFR system and of the
optimal recycle reactor change?

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
out = {}
print('P8: autocatalytic (Example 5.6) with X = 0.95')
k6, C0, Cf = 0.5, 1.0, 0.05; r = lambda C: k6 * C * (C0 - C)
tcs = (C0 - Cf) / r(Cf); t1 = (C0 - 0.5) / r(0.5); t2 = (1 / (k6 * C0)) * np.log(0.5 * (C0 - Cf) / (Cf * (C0 - 0.5)))
def tau_rec(R):
    Ci = (C0 + R * Cf) / (1 + R); return (R + 1) * quad(lambda c: 1 / r(c), Cf, Ci)[0]
res = minimize_scalar(tau_rec, bounds=(0.01, 10), method='bounded')
print(f'  CSTR tau = {tcs:.1f} min; CSTR ({t1:.2f}) + PFR ({t2:.2f}) = {t1+t2:.2f} min; optimal recycle R = {res.x:.2f}, tau = {res.fun:.2f} min')
out['P8'] = dict(tCSTR=tcs, comb=t1 + t2, Ropt=res.x, tauR=res.fun)

# ---- details of the written solution
res = {}
# P8 autocatalytic 95%
kc = 0.5; Xf = 0.95; r = lambda X: kc * X * (1 - X)
def taurec(R):
    X1 = R / (R + 1) * Xf; return (R + 1) * quad(lambda X: 1 / r(X), X1, Xf)[0]
o = minimize_scalar(taurec, bounds=(0.01, 3), method='bounded'); R = o.x; X1 = R / (R + 1) * Xf
res['P8'] = dict(cstr=Xf / r(Xf), c1=0.5 / r(0.5), pfr=2 * np.log(0.5 * Xf / (0.05 * 0.5)), Ropt=R, tau=o.fun, X1=X1, inv_in=1 / r(X1),
                 inv_mean=quad(lambda X: 1 / r(X), X1, Xf)[0] / (Xf - X1), tabR={str(a): taurec(a) for a in (0.1, 0.2, 0.3, 0.5, 1.0)})
for a, v in res.items():
    print(a, v)
