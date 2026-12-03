"""Example 3.7 - The activation energy of a pasteurization process.
From Reactions to Reactors, Chapter 3.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
warnings.filterwarnings("ignore")
R = 8.314

print('--- Example 3.7: pasteurization')
T1, T2 = 336.15, 347.15; ratio = 30 * 60 / 15
Ea = R * np.log(ratio) / (1 / T1 - 1 / T2)
print(f'k2/k1 = {ratio:.0f}, Ea = {Ea:.3g} J/mol')
