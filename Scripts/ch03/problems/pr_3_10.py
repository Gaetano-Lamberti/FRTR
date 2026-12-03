"""Problem 3.10.

For an elementary endothermic reaction with ΔHr=80 kJ mol−1, Ef=120 kJ mol−1 and ΔSr∘=30 J mol−1 K−1
(ν=0), sketch the energy diagram and compute Eb and k0f/k0b. At what temperature are the forward and
backward rate constants equal?

From Reactions to Reactors, Chapter 3; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
from scipy.optimize import fsolve
warnings.filterwarnings('ignore')
R = 8.314

print('P10: dH = 80 kJ/mol, Ef = 120 kJ/mol, dS = 30 J/(mol K)')
print(f'  Eb = {120-80} kJ/mol, k0f/k0b = exp(dS/R) = {np.exp(30/R):.1f}, kf = kb at T = dH/dS = {80e3/30:.0f} K')
