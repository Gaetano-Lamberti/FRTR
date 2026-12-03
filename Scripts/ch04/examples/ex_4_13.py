"""Example 4.13 - Third-order reaction.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_13.m).
"""
import numpy as np
from scipy.integrate import quad
t = np.array([0, 2, 4, 6, 8, 10, 14, 18, 24, 30.])
CA = np.array([8.02, 7.23, 6.55, 5.89, 5.72,
               5.35, 4.74, 4.46, 4.00, 3.67])
v = np.array([1, .890, .841, .814, .792,
              .782, .762, .754, .742, .734])
n0, nA0, nB0 = 24.06, 16.04, 8.02           # V0 = 1 m3
G1 = 0.5*(1/CA**2 - 1/CA[0]**2)             # (4.35)
f = lambda x: (1 - x/n0)**2/((nA0 - 2*x)**2*(nB0 - x))
G2 = np.array([quad(f, 0, n0*(1 - vi))[0] for vi in v])
for G in [G1, G2]:                          # numerical
    print('integral:     k = %.4g' % ((t @ G)/(t @ t)))
r = -np.gradient(CA, t)[1:-1]               # differential
n = np.polyfit(np.log(CA[1:-1]), np.log(r), 1)[0]
x = CA[1:-1]**3
print('differential: n = %.1f, k(n=3) = %.3g'
      % (n, (x @ r)/(x @ x)))
