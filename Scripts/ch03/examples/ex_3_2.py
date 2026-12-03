"""Example 3.2 - A reversible elementary reaction.
From Reactions to Reactors, Chapter 3.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
warnings.filterwarnings("ignore")
R = 8.314

print('--- Example 3.2: H2 + I2 = 2 HI, 700 K')
kf, KC, C0 = 0.05, 54.0, 10.0
kb = kf / KC; Xe = np.sqrt(KC) / (2 + np.sqrt(KC))
print(f'k_b = {kb:.2g} L/(mol s), r0 = {kf*1e-3*C0**2:.1e} mol/(m3 s), sqrt(K) = {np.sqrt(KC):.2f}, X_e = {Xe:.3f}')
