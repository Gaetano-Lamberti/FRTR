"""Example 2.1 - Extent and conversions in ammonia synthesis.
From Reactions to Reactors, Chapter 2.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq

print('--- Example 2.1: N2 + 3 H2 = 2 NH3, feed 1 N2, 2.5 H2, 0.5 Ar')
nu = np.array([-1, -3, 2, 0]); n0 = np.array([1.0, 2.5, 0, 0.5])
xmax = min(n0[i] / -nu[i] for i in range(4) if nu[i] < 0)
xi = 0.5; n = n0 + nu * xi
print(f'xi_max = {xmax:.3f} mol (H2 limiting); n = {n}, n_tot = {n.sum()} = {n0.sum()+nu.sum()*xi}')
print('x =', (n / n.sum()).round(3), f' X_N2 = {xi/n0[0]:.2f}, X_H2 = {3*xi/n0[1]:.2f}, xi/xi_max = {xi/xmax:.2f}')
