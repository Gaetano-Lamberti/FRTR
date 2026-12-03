"""Problem 7.5.

For the adiabatic CSTR of Example 7.3, find the range of space times in which three steady states
exist for a feed at 300 K.

From Reactions to Reactors, Chapter 7; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import numpy as np, json

# ---- results
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
print('P5: adiabatic CSTR (dT_ad = 75 K), T0 = 300 K: range of tau with three steady states')
def nss(tau, T0=300., dTad=75.):
    Tg = np.linspace(T0, T0 + dTad + 1, 40001); F = dTad * k(Tg) * tau / (1 + k(Tg) * tau) - (Tg - T0)
    return int((np.diff(np.sign(F)) != 0).sum())
taus = np.arange(1, 10, 0.01); m = np.array([nss(t) for t in taus]) >= 3
print(f'  three steady states for {taus[m].min():.2f} < tau < {taus[m].max():.2f} min')

# ---- details of the written solution
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P5
def roots(tau, T0=300., dTad=75., kap=0., Tc=300.):
    F = lambda T: dTad * k(T) * tau / (1 + k(T) * tau) - (T - T0) - kap * (T - Tc)
    Tg = np.linspace(min(T0, Tc) - 5, T0 + dTad + 5, 20001); v = F(Tg); i = np.where(np.diff(np.sign(v)))[0]
    return [brentq(F, Tg[j], Tg[j + 1]) for j in i]
taus = np.arange(3.0, 7.2, 0.005); n = np.array([len(roots(t)) for t in taus]); m = n >= 3
res['P5'] = dict(tlo=taus[m].min(), thi=taus[m].max(), states5=roots(5.0))
for a, v in res.items():
    print(a, v)
