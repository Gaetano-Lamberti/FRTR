"""Example 1.3 - Independent reactions in methane steam reforming.
From Reactions to Reactors, Chapter 1.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
R = 8.314

print('--- Example 1.3: steam reforming, CH4 H2O CO CO2 H2; elements C H O')
A = np.array([[1, 0, 1, 1, 0], [4, 2, 0, 0, 2], [0, 1, 1, 2, 0]])
nuR = np.array([[-1, 0], [-1, -1], [1, -1], [0, 1], [3, 1]])   # R1: CH4+H2O=CO+3H2 ; R2: CO+H2O=CO2+H2
NC = A.shape[1]; rA = np.linalg.matrix_rank(A)
print('rank A =', rA, ' NR max =', NC - rA, ' rank nu =', np.linalg.matrix_rank(nuR))
print('A nu =\n', A @ nuR)
print('rows of nu for CO and CO2:', nuR[[2, 3]].tolist(), ' det =', round(np.linalg.det(nuR[[2, 3]]), 3))
# thermochemistry at 298.15 K (Smith, Van Ness, Abbott data)
Hf = dict(CH4=-74520, H2O=-241818, CO=-110525, CO2=-393509, H2=0)
Gf = dict(CH4=-50460, H2O=-228572, CO=-137169, CO2=-394359, H2=0)
sp = ['CH4', 'H2O', 'CO', 'CO2', 'H2']
for j in range(2):
    dHj = sum(nuR[i, j] * Hf[s] for i, s in enumerate(sp)); dGj = sum(nuR[i, j] * Gf[s] for i, s in enumerate(sp))
    print(f'R{j+1}: dH = {dHj:+.0f} J/mol, dG = {dGj:+.0f} J/mol, K = {np.exp(-dGj/(R*298.15)):.1e}')
