"""Example 4.9 - Zero-order reaction.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_9.m).
"""
import numpy as np
t = np.array([0, 2, 4, 6, 8, 10, 12, 15, 18, 22.])
CA = np.array([24.06, 22.54, 20.89, 19.13, 17.75,
               16.10, 14.40, 12.11, 9.69, 6.49])
v = np.array([1, 1.066, 1.140, 1.220, 1.300,
              1.394, 1.489, 1.649, 1.822, 2.081])
C0, nub = 24.06, 1                  # A -> 2R: nu = 1
cdiff = lambda t, y: np.gradient(y, t)[1:-1]
for G in [C0 - CA, C0/nub*np.log(v)]:  # Eqs 4.28-29
    k = (t @ G) / (t @ t)            # line through 0
    print('integral:     k = %.3f' % k)
r1 = -cdiff(t, CA)                   # const V
r2 = C0/nub*cdiff(t, np.log(v))      # Eq. (4.14)
CA2 = C0*(2 - v)/v                   # A at var. V
for r, C in [(r1, CA[1:-1]), (r2, CA2[1:-1])]:
    n, lnk = np.polyfit(np.log(C), np.log(r), 1)
    print('differential: n = %.3f, mean r = %.3f'
          % (n, r.mean()))
