"""Example 4.12 - Second-order reaction with non-equimolar feed.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_12.m).
"""
import numpy as np
t = np.array([0, 1, 2, 3, 4, 6, 8, 10, 13, 16.])
CA = np.array([8.02, 6.95, 5.98, 5.06, 4.66,
               3.63, 2.81, 2.38, 1.75, 1.32])
v = np.array([1, .949, .908, .876, .843,
              .802, .768, .747, .722, .706])
CA0, CB0, n0, nub = 8.02, 16.04, 24.06, -1  # V0 = 1 m3
cdiff = lambda t, y: np.gradient(y, t)[1:-1]
CB = CA + (CB0 - CA0)
G1 = np.log(CB*CA0/(CA*CB0))/(CB0 - CA0)    # (4.33)
xi = n0*(1 - v); nA, nB = CA0 - xi, CB0 - xi
G2 = ((1 + nub*CA0/n0)*np.log(CA0/nA)
      - (1 + nub*CB0/n0)*np.log(CB0/nB))/(CB0 - CA0)
for G in [G1, G2]:                          # (4.34)
    print('integral:     k = %.4g' % ((t @ G)/(t @ t)))
r1 = -cdiff(t, CA); x1 = (CA*CB)[1:-1]
r2 = -n0*cdiff(t, np.log(v))                 # (4.14)
x2 = (nA*nB/v**2)[1:-1]
for r, x in [(r1, x1), (r2, x2)]:            # r = k CA CB
    print('differential: k = %.4g' % ((x @ r)/(x @ x)))
