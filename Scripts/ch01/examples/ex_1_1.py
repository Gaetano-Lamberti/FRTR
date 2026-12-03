"""Example 1.1 - Converting between composition measures.
From Reactions to Reactors, Chapter 1.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('--- Example 1.1: composition measures (CH4 + 3 H2O, 800 K, 20 bar)')
M = np.array([16.043, 18.015]); x = np.array([1, 3]) / 4
Mm = x @ M; w = x * M / Mm
C = 20e5 / (R * 800); Ci = x * C; rhoi = Ci * M / 1000
print(f'x = {x}, M = {Mm:.3f} g/mol, omega = {w.round(3)}')
print(f'C = {C:.1f} mol/m3, C_i = {Ci.round(1)} mol/m3, rho_i = {rhoi.round(2)} kg/m3, rho = {C*Mm/1000:.2f} kg/m3 (sum {rhoi.sum():.2f})')
