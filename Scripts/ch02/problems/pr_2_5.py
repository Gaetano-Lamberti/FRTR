"""Problem 2.5.

In a closed vessel of 0.5 m3, the reaction 2 A → B proceeds at a rate of consumption of A of 0.2 mol
m−3 s−1. Compute r, rB, dξ/dt and dnB/dt.

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P5: 2 A -> B, V = 0.5 m3, -r_A = 0.2'); r = 0.2 / 2
print(f'  r = {r}, r_B = {r}, dxi/dt = {r*0.5} mol/s, dn_B/dt = {r*0.5} mol/s')
