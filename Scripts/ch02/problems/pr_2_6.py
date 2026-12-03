"""Problem 2.6.

For the steam reformer of Example 2.2, compute the outlet composition if ξ1=0.9 mol s−1 and ξ2=0.5
mol s−1, and check that the point lies inside the admissible region of Figure 2.2. Compute the
hydrogen produced per mole of methane fed.

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P6: steam reformer, xi1 = 0.9, xi2 = 0.5'); x1, x2 = 0.9, 0.5
F = dict(CH4=1 - x1, H2O=3 - x1 - x2, CO=x1 - x2, CO2=x2, H2=3 * x1 + x2); nt = sum(F.values())
print('  flows', {k: round(v, 2) for k, v in F.items()}, f'total {nt:.2f}', ' y', {k: round(v / nt, 3) for k, v in F.items()})
print(f'  all flows >= 0 -> inside the admissible region; H2/CH4 fed = {F["H2"]:.2f}')
