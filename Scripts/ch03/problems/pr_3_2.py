"""Problem 3.2.

A gas-phase reaction of order 3/2 has kp=2.5×10-3 mol m−3 s−1 bar−3/2 at 500 K. Compute kC in SI
units.

From Reactions to Reactors, Chapter 3; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
from scipy.optimize import fsolve
warnings.filterwarnings('ignore')
R = 8.314

print('P2: order 3/2, kp = 2.5e-3 mol m-3 s-1 bar-1.5 at 500 K')
RT = R * 500; kC = 2.5e-3 * (RT / 1e5)**1.5; print(f'  kC = kp (RT)^1.5 (p in bar) = {kC:.3e} (mol/m3)^-0.5 s^-1')
