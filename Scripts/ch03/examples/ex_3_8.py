"""Example 3.8 - Kinetic parameters of the reverse reaction.
From Reactions to Reactors, Chapter 3.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
warnings.filterwarnings("ignore")
R = 8.314

print('--- Example 3.8: reverse reaction of H2 + I2 = 2 HI')
dH = 2 * 26.48e3 - 62.44e3; dS = 2 * 206.59 - 130.68 - 260.69
k0f, Ef = 1e11, 165e3
Eb = Ef - dH; k0b = k0f * np.exp(-dS / R)
kf = k0f * np.exp(-Ef / (R * 700)); kb = k0b * np.exp(-Eb / (R * 700))
print(f'dH = {dH/1e3:.2f} kJ/mol, dS = {dS:.2f} J/(mol K), Eb = {Eb/1e3:.1f} kJ/mol, k0b = {k0b:.2g}')
print(f'700 K: kf = {kf:.3f}, kb = {kb:.2g} L/(mol s), KC = {kf/kb:.0f}')
