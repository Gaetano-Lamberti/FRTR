"""Problem 6.10.

Show that for parallel reactions of equal order the overall fractional yield is the same in a batch
reactor, a PFR and a CSTR, whatever the conversion.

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

print('Problem 6.10 is a discussion: the solution is worked out in Appendix A4.')
