"""Problem 5.6.

A first-order reaction (k = 0.25 min−1) must reach 95% conversion with a feed of 20 L min−1. Compute
the volume of a single CSTR, of three equal CSTRs in series, and of a PFR.

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
print('P6: first order, k = 0.25 1/min, X = 0.95, v0 = 20 L/min')
k, v0 = 0.25, 20; t1 = 19 / k; t3 = 3 * (20**(1 / 3) - 1) / k; tp = np.log(20) / k
print(f'  1 CSTR: tau = {t1:.0f} min, V = {t1*v0:.0f} L;  3 CSTRs: tau_tot = {t3:.1f} min, V = {t3*v0:.0f} L ({t3*v0/3:.0f} L each);  PFR: V = {tp*v0:.0f} L')
