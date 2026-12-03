"""Example 5.3 - Gas-phase PFR with a change in the number of moles.
From Reactions to Reactors, Chapter 5. Python version of the listing (a MATLAB twin is in ex_5_3.m).
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
k, nA0, X = 0.050, 1.0, 0.90      # 1/s, mol/s
C0 = 1e5/(8.314*500)              # mol/m3, pure A
v0 = nA0/C0; eps = 1.0            # nu = 1, xA0 = 1
kt = (1 + eps)*np.log(1/(1 - X)) - eps*X   # Eq. (5.11)
print('V = %.2f m3 (Eq. 5.11)' % (kt/k*v0))
# same with the extent, Eq. (5.3): V = int dxi / r
r = lambda xi: k*C0*(nA0 - xi)/(nA0 + xi)
print('V = %.2f m3 (extent)' % quad(lambda x: 1/r(x), 0, 0.9)[0])
V0 = np.log(1/(1 - X))/k*v0       # eps neglected
f = lambda X: 2*np.log(1/(1 - X)) - X - k*V0/v0
print('eps = 0: V = %.2f m3 gives only X = %.2f'
      % (V0, brentq(f, 0.01, 0.999)))
