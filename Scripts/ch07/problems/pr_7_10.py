"""Problem 7.10.

For the endothermic reversible reaction A ⇌ R, show that the optimal temperature is the maximum
allowable temperature at all conversions.

From Reactions to Reactors, Chapter 7; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import numpy as np, json

print('Problem 7.10 is a discussion: the solution is worked out in Appendix A4.')
