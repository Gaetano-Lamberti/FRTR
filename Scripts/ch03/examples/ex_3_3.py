"""Example 3.3 - Hydrolysis in excess water.
From Reactions to Reactors, Chapter 3.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
warnings.filterwarnings("ignore")
R = 8.314

print('--- Example 3.3: hydrolysis in excess water')
print(f'max error = {0.5/50:.0%}, k = {2.5e-3/50:.1e} L/(mol s) = {2.5e-3/50*1e-3:.1e} m3/(mol s)')
