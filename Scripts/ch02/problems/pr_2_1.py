"""Problem 2.1.

A closed vessel contains 2 mol of SO2, 3 mol of O2 and 1 mol of SO3, and the reaction 2 SO2 + O2 ⇌ 2
SO3 takes place. Determine ξmin and ξmax and identify the limiting reactant. Express the mole
fractions as functions of ξ.

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P1-P2: 2 SO2 + O2 = 2 SO3, n0 = (2, 3, 1)')
nu = np.array([-2, -1, 2]); n0 = np.array([2., 3., 1.])
ximax = min(n0[i] / -nu[i] for i in range(3) if nu[i] < 0); ximin = max(-n0[i] / nu[i] for i in range(3) if nu[i] > 0)
print(f'  xi_min = {ximin}, xi_max = {ximax} (SO2 limiting); n = (2-2xi, 3-xi, 1+2xi), n_tot = 6 - xi')
xi = 0.8; print(f'  xi = 0.8: X_SO2 = {2*xi/2:.3f}, X_O2 = {xi/3:.3f}, xi/xi_max = {xi/ximax:.3f}, x = {((n0+nu*xi)/(6-xi)).round(3)}')
