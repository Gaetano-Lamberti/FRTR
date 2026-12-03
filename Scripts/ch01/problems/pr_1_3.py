"""Problem 1.3.

Write the stoichiometric numbers and verify the conservation of the elements and of mass for the
combustion of propane, C3H8 + 5 O2 → 3 CO2 + 4 H2O. Compute ν and comment on the change in the
number of moles.

From Reactions to Reactors, Chapter 1; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('P3: C3H8 + 5 O2 -> 3 CO2 + 4 H2O')
nu = np.array([-1, -5, 3, 4]); A = np.array([[3, 0, 1, 0], [8, 0, 0, 2], [0, 2, 2, 1]]); Mi = np.array([44.0956, 31.9988, 44.0095, 18.0153])
print(f'  A nu = {A @ nu}, sum nu M = {nu @ Mi:.4f}, nubar = {nu.sum()}')
