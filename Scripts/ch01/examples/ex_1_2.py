"""Example 1.2 - Ammonia synthesis.
From Reactions to Reactors, Chapter 1.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('--- Example 1.2: ammonia synthesis')
nu = np.array([-1, -3, 2]); Mn = np.array([28.014, 2.016, 17.031])
print('nu =', nu, ' nubar =', nu.sum(), ' sum nu_i M_i =', round(nu @ Mn, 4))
dHf, dGf = -46110., -16400.            # NH3(g), J/mol (Smith et al.)
dH, dG = 2 * dHf, 2 * dGf; K = np.exp(-dG / (R * 298.15))
print(f'(b) dH = {dH:.0f} J/mol, dG = {dG:.0f} J/mol, K = {K:.2e}')
print(f'(c) dH = {dH/2:.0f}, dG = {dG/2:.0f}, K = {np.exp(-dG/2/(R*298.15)):.2e} = sqrt(K) = {np.sqrt(K):.2e}')
