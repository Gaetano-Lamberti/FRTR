"""Example 2.2 - Composition and extents in steam reforming.
From Reactions to Reactors, Chapter 2.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq

print('--- Example 2.2: steam reformer, x_CH4 = x_CO2 = 0.0556')
xi1 = brentq(lambda x: (1 - x) / (4 + 2 * x) - 0.0556, 0, 1)
ntot = 4 + 2 * xi1; xi2 = 0.0556 * ntot
x1, x2 = round(xi1, 2), round(xi2, 2)       # the text uses the rounded values 0.70, 0.30
F = dict(CH4=1 - x1, H2O=3 - x1 - x2, CO=x1 - x2, CO2=x2, H2=3 * x1 + x2)
print(f'xi1 = {xi1:.4f}, n_tot = {ntot:.3f}, xi2 = {xi2:.4f} (rounded {x1}, {x2})')
print('outlet', {k: round(v, 2) for k, v in F.items()})
print(f"C: {F['CH4'] + F['CO'] + F['CO2']:.2f}  H: {4 * F['CH4'] + 2 * F['H2O'] + 2 * F['H2']:.2f}  O: {F['H2O'] + F['CO'] + 2 * F['CO2']:.2f}")
print(f'X_CH4 = {x1}, X_H2O = {(x1+x2)/3:.3f} (partial {x1/3:.3f} + {x2/3:.3f}); CO2/C conv = {x2/x1:.2f}; H2 per CH4 conv = {F["H2"]/x1:.2f}')
