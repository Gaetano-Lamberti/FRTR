"""Problem 5.7.

Repeat Example 5.5 for a reaction of order 1/2, with kACA0-1/2τ=1 for each reactor, and show that
the CSTR should now come first.

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
print('P7: order 1/2, Da = 1 per reactor')
pfr = lambda c, Da=1: (np.sqrt(c) - Da / 2)**2
cstr = lambda c, Da=1: brentq(lambda x: c - x - Da * np.sqrt(x), 0, c)
X_pc = 1 - cstr(pfr(1.0)); X_cp = 1 - pfr(cstr(1.0))
print(f'  PFR then CSTR: X = {X_pc:.3f};  CSTR then PFR: X = {X_cp:.3f}')
