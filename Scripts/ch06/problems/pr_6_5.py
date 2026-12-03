"""Problem 6.5.

For the first-order reactions in series A → R → S with k1 = 0.30 and k2 = 0.050 min−1, compute the
optimal space time and the maximum yield of R in a PFR and in a CSTR. Repeat for k1=k2, and show
that the PFR then gives CR,max/CA0=1/e at kτ=1.

From Reactions to Reactors, Chapter 6; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize_scalar, fsolve
import numpy as np, json
from scipy.integrate import solve_ivp, quad
from scipy.optimize import fsolve, minimize_scalar

# ---- results
print('P5: A -> R -> S, k1 = 0.30, k2 = 0.050 1/min')
for k1, k2 in ((0.30, 0.050), (0.2, 0.2)):
    if k1 != k2:
        tP = np.log(k2 / k1) / (k2 - k1); CRP = (k1 / k2)**(k2 / (k2 - k1))
    else:
        tP = 1 / k1; CRP = np.exp(-1)
    tC = 1 / np.sqrt(k1 * k2); CRC = 1 / (np.sqrt(k2 / k1) + 1)**2
    print(f'  k1 = {k1}, k2 = {k2}: PFR tau_opt = {tP:.2f} min, C_R,max/C_A0 = {CRP:.3f};  CSTR tau_opt = {tC:.2f} min, {CRC:.3f}')

# ---- details of the written solution
res = {}
# P5 equal k details
res['P5'] = dict(tauP=np.log(0.05 / 0.3) / (0.05 - 0.3), CRP=(0.3 / 0.05)**(0.05 / (0.05 - 0.3)), tauC=1 / np.sqrt(0.015), CRC=1 / (np.sqrt(0.05 / 0.3) + 1)**2,
                 XP=1 - np.exp(-0.3 * np.log(6) / 0.25), XC=1 - 1 / (1 + 0.3 / np.sqrt(0.015)))
for a, v in res.items():
    print(a, v)
