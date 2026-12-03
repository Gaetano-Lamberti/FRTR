"""Problem 7.3.

For the reaction of Example 7.2, compute Topt with Eq. (7.5) at XA = 0.5 and 0.8, and check the
values given in the example.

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
print('P3: T_opt (Eq. 7.5) for Example 7.2 (Ef = 50, Eb = 110 kJ/mol, kf(300) = 0.05 1/min, KC(300) = 100)')
Ef, Eb = 50e3, 110e3; kf300 = 0.05; kb300 = kf300 / 100.
k0f = kf300 * np.exp(Ef / (R * 300)); k0b = kb300 * np.exp(Eb / (R * 300))
for X in (0.5, 0.8):
    T = (Eb - Ef) / (R * np.log(Eb * k0b * X / (Ef * k0f * (1 - X)))); print(f'  X = {X}: T_opt = {T:.1f} K')

# ---- details of the written solution
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P3
Ef, Eb = 50e3, 110e3; kf300 = 0.05; kb300 = kf300 / 100.; k0f = kf300 * np.exp(Ef / (R * 300)); k0b = kb300 * np.exp(Eb / (R * 300))
Topt = lambda X: (Eb - Ef) / (R * np.log(Eb * k0b * X / (Ef * k0f * (1 - X))))
res['P3'] = dict(T05=Topt(0.5), T08=Topt(0.8), X370=brentq(lambda X: Topt(X) - 370, 0.05, 0.9), k0f=k0f, k0b=k0b)
for a, v in res.items():
    print(a, v)
