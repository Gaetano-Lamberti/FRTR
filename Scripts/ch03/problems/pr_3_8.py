"""Problem 3.8.

The rate constant of a first-order reaction is 1.0×10-4 s−1 at 300 K and 3.0×10-3 s−1 at 330 K.
Compute Ea and k0, and predict k at 350 K.

From Reactions to Reactors, Chapter 3; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
from scipy.optimize import fsolve
warnings.filterwarnings('ignore')
R = 8.314

print('P8: k = 1e-4 (300 K), 3e-3 (330 K) s-1')
Ea = R * np.log(30) / (1 / 300 - 1 / 330); k0 = 1e-4 * np.exp(Ea / (R * 300))
print(f'  Ea = {Ea/1e3:.1f} kJ/mol, k0 = {k0:.2e} s-1, k(350 K) = {k0*np.exp(-Ea/(R*350)):.2e} s-1')
