"""Example 3.5 - Enzyme kinetics.
From Reactions to Reactors, Chapter 3.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
warnings.filterwarnings("ignore")
R = 8.314

print('--- Example 3.5: Michaelis-Menten (PSSH, numerical check)')
k1, km1, k2, E0 = 2.0, 1.0, 0.5, 0.01
KM = (km1 + k2) / k1
for S in (0.5, 2.0, 10.0):
    CES = k1 * E0 * S / (k1 * S + km1 + k2)          # from k1 (E0 - ES) S = (km1 + k2) ES
    print(f'  C_S = {S}: r = k2 C_ES = {k2*CES:.6f};  r_max C_S/(K_M + C_S) = {k2*E0*S/(KM+S):.6f}')
