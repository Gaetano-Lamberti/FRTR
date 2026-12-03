"""Problem 1.2.

An aqueous solution contains 10 wt% of acetic acid. Compute the mole fractions of acid and water
and, taking the density of the solution as 1013 kg m−3, the molar concentration of the acid.

From Reactions to Reactors, Chapter 1; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('P2: 10 wt% acetic acid'); na, nw = 10 / 60.052, 90 / 18.0153
print(f'  x_acid = {na/(na+nw):.4f}, x_water = {nw/(na+nw):.4f}, C_acid = {0.10*1013/0.060052:.0f} mol/m3 = {0.10*1013/0.060052/1000:.3f} mol/L')
