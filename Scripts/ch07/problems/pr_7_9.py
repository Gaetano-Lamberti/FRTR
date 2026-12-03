"""Problem 7.9.

Two parallel reactions have Ea1 = 80 kJ mol−1 (desired) and Ea2 = 50 kJ mol−1, with k2/k1 = 1 at 350
K. Compute k2/k1 at 320 and 380 K, and choose the temperature.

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
print('P9: Ea1 = 80 (desired), Ea2 = 50 kJ/mol, k2/k1 = 1 at 350 K')
for T in (320, 380): print(f'  T = {T} K: k2/k1 = {np.exp((80e3-50e3)/R*(1/T-1/350)):.2f}')

# ---- details of the written solution
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P9
res['P9'] = {T: dict(ratio=np.exp(30e3 / R * (1 / T - 1 / 350))) for T in (320, 350, 380)}
for T in res['P9']: res['P9'][T]['phi'] = 1 / (1 + res['P9'][T]['ratio'])
res['P9'] = {str(a): v for a, v in res['P9'].items()}
for a, v in res.items():
    print(a, v)
