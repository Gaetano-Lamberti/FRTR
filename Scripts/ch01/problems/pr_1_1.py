"""Problem 1.1.

Air can be approximated as a mixture of 79 mol% N2 and 21 mol% O2. Compute its mean molar mass, its
mass fractions and, at 25 °C and 1 atm, its total molar concentration and density.

From Reactions to Reactors, Chapter 1; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('P1: air'); M = np.array([28.0134, 31.9988]); x = np.array([0.79, 0.21])
Mm = x @ M; C = 101325 / (R * 298.15)
print(f'  M = {Mm:.2f} g/mol, omega = {(x*M/Mm).round(3)}, C = {C:.2f} mol/m3, rho = {C*Mm/1000:.3f} kg/m3')
