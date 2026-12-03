"""Problem 7.4.

Repeat Example 7.2(c) with a single adiabatic stage, and find the maximum conversion it can reach
for an inlet temperature of 320 K.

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
print('P4: single adiabatic stage, T_in = 320 K, dT_ad = 60 K')
K = lambda T: 100 * np.exp(60e3 / R * (1 / T - 1 / 300)); Xe = lambda T: K(T) / (1 + K(T))
X = brentq(lambda X: X - Xe(320 + 60 * X), 0, 1); print(f'  max X = {X:.3f} at T = {320+60*X:.0f} K')

# ---- details of the written solution
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P4
Ef, kf300 = 50e3, 0.05             # Example 7.2, as in Problem 7.3
K = lambda T: 100 * np.exp(60e3 / R * (1 / T - 1 / 300)); Xe = lambda T: K(T) / (1 + K(T))
kf = lambda T: kf300 * np.exp(-Ef / R * (1 / T - 1 / 300))
r4 = lambda X, Tin: kf(Tin + 60 * X) * ((1 - X) - X / K(Tin + 60 * X))
Xmax = brentq(lambda X: X - Xe(320 + 60 * X), 0, 1)
T08 = brentq(lambda T: Xe(T) - 0.8, 300, 400)
res['P4'] = dict(Xmax=Xmax, Tmax=320 + 60 * Xmax, tau60=quad(lambda x: 1 / r4(x, 320), 0, 0.60)[0], tau62=quad(lambda x: 1 / r4(x, 320), 0, 0.62)[0],
                 Te08=T08, Tin08=T08 - 48, tau08_290=quad(lambda x: 1 / r4(x, 290), 0, 0.8)[0], Xmax290=brentq(lambda X: X - Xe(290 + 60 * X), 0, 1))
for a, v in res.items():
    print(a, v)
