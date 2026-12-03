"""Example 2.8 - Energy balance of a sulfur dioxide converter.
From Reactions to Reactors, Chapter 2.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq

print('--- Example 2.8: SO2 converter')
sp = ['SO2', 'SO3', 'O2', 'N2']; nu = np.array([-1, 1, -0.5, 0])
Hf = np.array([-296.9, -395.2, 0, 0]) * 1e3
cp440 = np.array([46.23, np.nan, 31.17, 29.79]); cp510 = np.array([47.03, 66.40, 31.51, 30.00])
n0 = np.array([7.80, 0, 10.80, 81.40]); xi = 0.95 * 7.80; n = n0 + nu * xi
H0 = np.nan_to_num(n0 * (Hf + cp440 * (440 - 25))); H1 = n * (Hf + cp510 * (510 - 25))
for i, s in enumerate(sp): print(f'{s:4s} n0 = {n0[i]:6.2f}  n0H0 = {H0[i]/1e3:8.1f} kW   n = {n[i]:6.3f}  nH = {H1[i]/1e3:8.1f} kW')
print(f'totals: {n0.sum():.2f} {H0.sum()/1e3:.1f} kW   {n.sum():.3f} {H1.sum()/1e3:.1f} kW;  xi = {xi:.2f} mol/s')
Q = H1.sum() - H0.sum(); dHr = nu @ Hf
s1 = (n * cp510 * 485).sum(); s0 = np.nansum(n0 * cp440 * 415)
print(f'Q = {Q/1e3:.1f} kW; extent form: {s1/1e3:.1f} - {s0/1e3:.1f} + {xi*dHr/1e3:.1f} = {(s1-s0+xi*dHr)/1e3:.1f} kW (dHr = {dHr/1e3:.1f} kJ/mol)')
