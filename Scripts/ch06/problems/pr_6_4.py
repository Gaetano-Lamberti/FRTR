"""Problem 6.4.

Derive Eqs. (6.15) for the reactions in series in a CSTR.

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

print('Problem 6.4 is a derivation: the solution is worked out in Appendix A4.')
