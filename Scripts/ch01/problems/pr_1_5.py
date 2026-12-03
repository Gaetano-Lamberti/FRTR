"""Problem 1.5.

In the synthesis of methanol from syngas, the species CO, CO2, H2, H2O and CH3OH are present. Build
the element matrix, determine the maximum number of independent reactions, propose a set of
independent reactions and identify the reaction invariants.

From Reactions to Reactors, Chapter 1; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('P5: methanol synthesis, species CO CO2 H2 H2O CH3OH, elements C H O')
A = np.array([[1, 1, 0, 0, 1], [0, 0, 2, 2, 4], [1, 2, 0, 1, 1]])
nuR = np.array([[-1, 1], [0, -1], [-2, -1], [0, 1], [1, 0]])     # R1: CO + 2 H2 = CH3OH ; R2: CO2 + H2 = CO + H2O
print(f'  rank A = {np.linalg.matrix_rank(A)}, NR max = {5-np.linalg.matrix_rank(A)}, rank nu = {np.linalg.matrix_rank(nuR)}, A nu = {(A@nuR).ravel()}')
