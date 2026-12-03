"""Problem 6.9.

Repeat Example 6.1 with k2 = 0.50 L mol−1 min−1 replaced by k2 = 0.050 L mol−1 min−1. Is the
difference between the two reactors still significant?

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
print('P9: Example 6.1 with k2 = 0.05 (k1 = 0.5, CA0 = 1, X = 0.9)')
k1, k2 = 0.5, 0.05; phi = lambda C: k1 * C / (k1 * C + k2 * C**2)
print(f'  CSTR Y_R = {phi(0.1)*0.9:.3f}, PFR Y_R = {quad(phi, 0.1, 1)[0]:.3f}  (with k2 = 0.5: CSTR {0.5*0.1/(0.5*0.1+0.5*0.01)*0.9:.3f}, PFR {quad(lambda C: 0.5/(0.5+0.5*C), 0.1, 1)[0]:.3f})')

# ---- details of the written solution
res = {}
# P9
k1, k2 = 0.5, 0.05
res['P9'] = dict(PhiC=1 / (1 + 0.1 * 0.1), YC=0.9 / (1 + 0.01), PhiP=np.log(1.1 / 1.01) / (0.1 * 0.9), YP=np.log(1.1 / 1.01) / 0.1,
                 tauC=0.9 / (k1 * 0.1 + k2 * 0.01), tauP=quad(lambda c: 1 / (k1 * c + k2 * c * c), 0.1, 1)[0])
for a, v in res.items():
    print(a, v)
