"""Problem 2.10.

An aerobic waste-water treatment basin of 5000 m3 consumes 2 t of oxygen per day. Estimate -rO2 and
compare it with the value of Example 2.6.

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P10: waste-water basin'); rO2 = 2e6 / 31.9988 / 86400 / 5000; print(f'  -r_O2 = {rO2:.2e} mol/(m3 s); human body (Ex. 2.6) 2.0e-3 -> ratio {2.0e-3/rO2:.0f}')
