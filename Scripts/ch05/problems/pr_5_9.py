"""Problem 5.9.

For a first-order reaction at 90% conversion, compute kτ for a recycle reactor with R = 1, and
compare it with the PFR and the CSTR.

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
out = {}
print('P9: first order, X = 0.9, recycle R = 1')
R = 1; X1 = R / (R + 1) * 0.9; kt = (R + 1) * np.log((1 + R * 0.1) / ((R + 1) * 0.1))
print(f'  X_A1 = {X1:.2f}, k tau = {kt:.2f} (PFR {np.log(10):.2f}, CSTR {9:.1f})')
out['P9'] = kt
