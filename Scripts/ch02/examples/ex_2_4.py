"""Example 2.4 - Rates of the species.
From Reactions to Reactors, Chapter 2.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq

print('--- Example 2.4: rates of the species (V = 2 m3, -r_H2 = 0.6)')
r = 0.6 / 3; V = 2
print(f'r = {r:.2f}, r_N2 = {-r:.2f}, r_NH3 = {2*r:.2f} mol/(m3 s), dxi/dt = {r*V:.2f} mol/s, dn_NH3/dt = {2*r*V:.2f} mol/s; with the halved equation r = {0.6/1.5:.2f}')
