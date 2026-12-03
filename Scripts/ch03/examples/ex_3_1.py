"""Example 3.1 - Units and conversions of a rate constant.
From Reactions to Reactors, Chapter 3.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
warnings.filterwarnings("ignore")
R = 8.314

print('--- Example 3.1: 2 NO2 -> 2 NO + O2, 600 K')
kp = 4.0e-5 * 1e-6; RT = R * 600
kC = kp * RT**2; k = kC / 2; C = 50e3 / RT; r = k * C**2
print(f'RT = {RT:.0f}, k_C,NO2 = {kC:.3g} m3/(mol s), k = {k:.3g}, C = {C:.2f} mol/m3, r = {r:.3f}, -r_NO2 = {2*r:.3f} (check {4e-5*50**2:.3f})')
