"""Problem 1.7.

A gas mixture contains NO, NO2, N2O4, O2 and N2. Assuming that N2 is inert (the reactions involving
it are kinetically blocked), determine the number of independent reactions and the reaction
invariants.

From Reactions to Reactors, Chapter 1; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('P7: NO NO2 N2O4 O2 N2, N2 inert')
A = np.array([[1, 1, 2, 0, 2], [1, 2, 4, 2, 0]])
nuR = np.array([[-2, 0], [2, -2], [0, 1], [-1, 0], [0, 0]])   # 2 NO + O2 = 2 NO2 ; 2 NO2 = N2O4
Ar = A[:, :4]
print(f'  rank A (all) = {np.linalg.matrix_rank(A)} -> NR <= {5-np.linalg.matrix_rank(A)}; without N2: rank = {np.linalg.matrix_rank(Ar)} -> NR = {4-np.linalg.matrix_rank(Ar)}')
print(f'  rank nu = {np.linalg.matrix_rank(nuR)}, A nu = {(A@nuR).ravel()}, invariants = {5-2}')
# null space check: the invariants are rows w with w nu = 0
W = np.array([[1, 1, 2, 0, 0], [1, 2, 4, 2, 0], [0, 0, 0, 0, 1]])
print('  invariant rows (N in NOx, O, N2): w nu =', (W @ nuR).ravel())
