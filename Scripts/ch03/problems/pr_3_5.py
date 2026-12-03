"""Problem 3.5.

For the Michaelis–Menten law, find the substrate concentration (as a multiple of KM) at which the
apparent order is 0.9, 0.5 and 0.1. Over what range of concentration does a first-order law
approximate the rate within 10%?

From Reactions to Reactors, Chapter 3; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
from scipy.optimize import fsolve
warnings.filterwarnings('ignore')
R = 8.314

print('P5: Michaelis-Menten apparent order n = KM/(KM + CS)')
for n in (0.9, 0.5, 0.1): print(f'  n = {n}: CS = {1/n-1:.3f} KM')
print(f'  first-order law within 10% for CS <= {1/0.9-1:.3f} KM')
