"""Example 2.3 - Equilibrium of the water–gas shift.
From Reactions to Reactors, Chapter 2.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq

print('--- Example 2.3: WGS at 1100 K, K = 1')
xa = brentq(lambda x: x**2 / (1 - x)**2 - 1, 1e-9, 1 - 1e-9)
xb = brentq(lambda x: x**2 / ((1 - x) * (2 - x)) - 1, 1e-9, 1 - 1e-9)
print(f'(a) xi_e = {xa:.3f}, X = {xa:.3f}; (b) xi_e = {xb:.4f}, X_CO = {xb:.3f}, X_H2O = {xb/2:.3f}')
