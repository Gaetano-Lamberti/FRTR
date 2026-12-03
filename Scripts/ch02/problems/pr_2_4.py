"""Problem 2.4.

For ammonia synthesis with a stoichiometric feed (1 mol N2, 3 mol H2), write the equilibrium
condition, Eq. (2.14), as an equation in ξ and solve it numerically (in MATLAB or Python) for
K=1.5×10-5 at p = 100, 200 and 300 bar. Comment on the effect of pressure.

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P4: NH3, stoichiometric feed, K = 1.5e-5')
for p in (100, 200, 300):
    f = lambda x: (2 * x)**2 * (4 - 2 * x)**2 / ((1 - x) * (3 - 3 * x)**3) / p**2 - 1.5e-5
    x = brentq(f, 1e-9, 1 - 1e-9); print(f'  p = {p} bar: xi_e = {x:.4f}, X = {x:.3f}, y_NH3 = {2*x/(4-2*x):.3f}')
