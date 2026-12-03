"""Problem 2.8.

A reactor is fed with ethylene and steam, and ethanol is formed by C2H4 + H2O ⇌ C2H5OH, while a
small amount of diethyl ether is formed by 2 C2H5OH ⇌ (C2H5)2O + H2O. Determine NC, NR and the
number of equations needed to describe the reactor at steady state, assuming uniform pressure.

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P8: ethylene hydration + ether: species C2H4 H2O EtOH Et2O, elements C H O')
A = np.array([[2, 0, 2, 4], [4, 2, 6, 10], [0, 1, 1, 1]]); print(f'  rank A = {np.linalg.matrix_rank(A)} -> NR <= {4-np.linalg.matrix_rank(A)}; the two reactions are independent -> NR = 2')
