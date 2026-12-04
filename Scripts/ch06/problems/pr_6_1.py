"""Problem 6.1.

At the outlet of a reactor fed with 10 mol s−1 of A, where the reactions A → R and 2 A → S take
place, the flow rates are 2.0 mol s−1 of A, 6.0 of R and 1.0 of S. Compute the conversion of A, the
extents of the two reactions, the yield, the overall fractional yield and the overall selectivity of R.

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
print('P1: A -> R, 2 A -> S; F_A0 = 10, F_A = 2, F_R = 6, F_S = 1 mol/s')
x1, x2 = 6.0, 1.0; print(f'  X_A = {(10-2)/10:.2f}, xi1 = {x1}, xi2 = {x2} (check {x1+2*x2} = 8), Y_R = {6/10:.2f}, Phi_R = {6/8:.2f}')
print(f'  S_R = F_R/F_S = {6/1:.1f} (Phi_R = {6/8:.2f}, not S_R/(1 + S_R) = {6/7:.2f}: reaction 2 consumes 2 A per S)')
