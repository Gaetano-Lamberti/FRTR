"""Problem 1.6.

Show that the three reactions R1, R2 and R3 of Section 1.6.1 satisfy Eq. (1.19), and compute the
rank of their stoichiometric matrix.

From Reactions to Reactors, Chapter 1; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('P6: R1, R2, R3 of steam reforming (species CH4 H2O CO CO2 H2)')
A = np.array([[1, 0, 1, 1, 0], [4, 2, 0, 0, 2], [0, 1, 1, 2, 0]])
nu3 = np.array([[-1, 0, -1], [-1, -1, -2], [1, -1, 0], [0, 1, 1], [3, 1, 4]])
print(f'  A nu =\n{A @ nu3}\n  rank nu = {np.linalg.matrix_rank(nu3)}')
