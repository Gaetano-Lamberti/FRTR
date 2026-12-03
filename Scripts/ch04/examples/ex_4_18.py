"""Example 4.18 - Reactions in series.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_18.m).
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid
t = np.array([0, 1, 2, 3, 4, 6, 8, 10, 13, 16, 20, 25, 30.])
CA = np.array([1, .811, .673, .552, .448, .303, .209,
               .140, .077, .044, .015, .011, .000])
CR = np.array([0, .181, .301, .380, .440, .499, .495,
               .470, .389, .331, .242, .145, .093])
CS = 1 - CA - CR                            # invariant
ok = CA > 0.05
G = np.log(1/CA[ok])                        # Eq. (4.30)
k1 = (t[ok] @ G)/(t[ok] @ t[ok])
I = cumulative_trapezoid(CR, t, initial=0)  # Eq. (4.41)
k2 = (I @ CS)/(I @ I)
tmax = np.log(k2/k1)/(k2 - k1)
CRmax = (k1/k2)**(k2/(k2 - k1))
print('k1 = %.3f, k2 = %.4f 1/min' % (k1, k2))
print('t_max = %.1f min, CR,max = %.2f mol/L' % (tmax, CRmax))
