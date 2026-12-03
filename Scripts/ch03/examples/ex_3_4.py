"""Example 3.4 - The hydrogen–bromine reaction.
From Reactions to Reactors, Chapter 3.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
warnings.filterwarnings("ignore")
R = 8.314

print('--- Example 3.4: H2 + Br2 (PSSH, checked numerically with arbitrary constants)')
from scipy.optimize import fsolve
rng = np.random.default_rng(1)
for _ in range(3):
    k1, km1, k2, k3, km2 = rng.uniform(0.5, 5, 5); H2, Br2, HBr = rng.uniform(0.1, 2, 3)
    def res(z):
        Br, H = np.exp(z)
        r1, rm1, r2, r3, rm2 = k1*Br2, km1*Br**2, k2*Br*H2, k3*H*Br2, km2*H*HBr
        return [2*r1 - 2*rm1 - r2 + r3 + rm2, r2 - r3 - rm2]
    Br, H = np.exp(fsolve(res, [0, 0], xtol=1e-14))
    r_mech = k3 * H * Br2
    r_law = k2 * np.sqrt(k1/km1) * H2 * np.sqrt(Br2) / (1 + km2/k3 * HBr/Br2)
    print(f'  r (mechanism) = {r_mech:.6f}   r (rate law) = {r_law:.6f}')
