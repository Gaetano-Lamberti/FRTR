"""Problem 5.2.

An enzymatic reaction follows the Michaelis–Menten law with rmax = 0.20 mol L−1 min−1 and KM = 4.0
mol L−1. A feed of 5.0 L min−1 with CS0 = 10 mol L−1 must be converted to 90%. Compute the volume of
a CSTR and of a PFR.

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
print('P2: Michaelis-Menten, rmax = 0.20, KM = 4.0, CS0 = 10, X = 0.9, v0 = 5 L/min')
rm, KM, C0, v0 = 0.20, 4.0, 10.0, 5.0; C = 1.0
tC = (C0 - C) / (rm * C / (KM + C)); tP = (KM * np.log(C0 / C) + (C0 - C)) / rm
print(f'  CSTR tau = {tC:.0f} min, V = {tC*v0:.0f} L;  PFR tau = {tP:.1f} min, V = {tP*v0:.0f} L')
