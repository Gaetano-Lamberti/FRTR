"""Problem 1.4.

For the oxidation of sulfur dioxide, SO2 + ½ O2 ⇌ SO3, compute ΔHr∘ and K at 298.15 K from tabulated
formation data, and repeat the calculation for the reaction written as 2 SO2 + O2 ⇌ 2 SO3.

From Reactions to Reactors, Chapter 1; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('P4: SO2 + 1/2 O2 = SO3 (Appendix A1)')
dH = -395.72 - (-296.84); dG = -370.95 - (-300.12); K = np.exp(-dG * 1e3 / (R * 298.15))
print(f'  dH = {dH:.2f} kJ/mol, dG = {dG:.2f} kJ/mol, K = {K:.3e};  2 SO2 + O2 = 2 SO3: dH = {2*dH:.2f}, dG = {2*dG:.2f}, K = {K**2:.3e}')
