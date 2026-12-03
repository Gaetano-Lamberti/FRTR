"""Example 2.5 - The rate of reaction in a rocket engine.
From Reactions to Reactors, Chapter 2.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq

print('--- Example 2.5: rocket engine')
xidot = 108 / 0.018; Vc = np.pi * 0.60**2 / 4 * 0.75; r = xidot / Vc
print(f'xi_dot = {xidot:.0f} mol/s, V = {Vc:.3f} m3, r = {r:.3g}, -r_H2 = {r:.3g}, -r_O2 = {r/2:.3g} mol/(m3 s), q = {242e3*r:.1e} W/m3')
