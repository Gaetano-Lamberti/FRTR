"""Problem 2.9.

A household gas boiler burns 1.2 m3 h−1 of methane (measured at 15 °C and 1 atm) in a combustion
chamber of about 2 L. Estimate the mean rate of reaction of CH4 + 2 O2 → CO2 + 2 H2O in the chamber
and place it in Figure 2.4.

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P9: household boiler'); nd = 101325 * 1.2 / 3600 / (R * 288.15); print(f'  n_CH4 = {nd:.4f} mol/s, r = {nd/0.002:.1f} mol/(m3 s)')
