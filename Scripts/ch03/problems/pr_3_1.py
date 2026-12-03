"""Problem 3.1.

A liquid-phase reaction A + 2 B → C has the rate law -rA=0.2 CA CB, with concentrations in mol L−1
and time in minutes. Write the rate law in SI units, referred to the rate of reaction r and to the
rate of consumption of B.

From Reactions to Reactors, Chapter 3; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
from scipy.optimize import fsolve
warnings.filterwarnings('ignore')
R = 8.314

print('P1: A + 2 B -> C, -r_A = 0.2 CA CB [L/(mol min)]')
k = 0.2e-3 / 60; print(f'  r = -r_A = {k:.3e} CA CB [m3/(mol s)];  -r_B = 2 r = {2*k:.3e} CA CB')
