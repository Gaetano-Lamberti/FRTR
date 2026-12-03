"""Example 2.6 - The metabolic rate of a person.
From Reactions to Reactors, Chapter 2.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq

print('--- Example 2.6: metabolic rate')
nglu = 6000 / 2816; xidot = nglu / 86400; V = 75 / 1000; r = xidot / V
print(f'glucose {nglu:.2f} mol/d, xi_dot = {xidot:.3g} mol/s, r = {r:.2g}, -r_O2 = {6*r:.2g} mol/(m3 s), power = {6000e3/86400:.0f} W ({6000e3/86400/V:.0f} W/m3)')
