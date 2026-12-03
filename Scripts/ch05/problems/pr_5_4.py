"""Problem 5.4.

The elementary liquid-phase reaction A + B ⇌ R + S, with KC = 4 and kfCA0 = 0.50 min−1, is fed with
an equimolar mixture of A and B and no products. Compute the equilibrium conversion and the space
time needed for XA = 0.60 in a CSTR and in a PFR (the latter with a spreadsheet).

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
out = {}
print('P4: A + B = R + S, KC = 4, kf CA0 = 0.5 1/min, X = 0.6')
KC, a = 4.0, 0.5; rate = lambda X: a * ((1 - X)**2 - X**2 / KC)
Xe = brentq(rate, 0, 0.999); tC = 0.6 / rate(0.6); tP = quad(lambda X: 1 / rate(X), 0, 0.6)[0]
print(f'  X_e = {Xe:.4f}, CSTR tau = {tC:.1f} min, PFR tau = {tP:.2f} min')
out['P4'] = dict(tauCSTR=tC, tauPFR=tP)

# ---- details of the written solution
res = {}
# P4 trapezoidal check
f = lambda X: 1 / ((1 - X)**2 - X**2 / 4)
def trap(h):
    X = np.arange(0, 0.6 + h / 2, h); y = f(X); return np.sum((y[1:] + y[:-1]) / 2 * np.diff(X)) / 0.5
exact = (-np.log(1 - 1.5 * 0.6) + np.log(1 - 0.5 * 0.6)) / 0.5
res['P4'] = dict(Xe=2 / 3, cstr=0.6 / (0.5 * (0.16 - 0.09)), exact=exact, h05=trap(0.05), h01=trap(0.01), h005=trap(0.005))
for a, v in res.items():
    print(a, v)
