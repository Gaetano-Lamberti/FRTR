"""Problem 2.3.

Repeat Example 2.3 for a feed of 1 mol of CO, 1 mol of H2O and 1 mol of CO2. Explain why the
equilibrium extent decreases.

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P3: WGS K = 1, feed CO 1, H2O 1, CO2 1')
xe = brentq(lambda x: x * (1 + x) / (1 - x)**2 - 1, 0, 0.999); print(f'  xi_e = {xe:.4f} (1/3), X_CO = {xe:.3f} (vs 0.5 without CO2)')
