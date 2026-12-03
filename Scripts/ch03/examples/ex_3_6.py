"""Example 3.6 - Unimolecular reactions: the Lindemann mechanism.
From Reactions to Reactors, Chapter 3.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
warnings.filterwarnings("ignore")
R = 8.314

print('--- Example 3.6: Lindemann, k_uni/k_inf = C_M/(C_M + k2/km1)')
k1, km1, k2 = 1.0, 10.0, 1.0
for CM in (1e-3, 1e-1, 1e1, 1e3):
    kuni = k1 * k2 * CM / (km1 * CM + k2)
    print(f'  C_M = {CM:g}: k_uni = {kuni:.4g}, k_inf = {k1*k2/km1:.4g}, k1 C_M = {k1*CM:.4g}')
