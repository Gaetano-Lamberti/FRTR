"""Example 4.10 - First-order reaction.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_10.m).
"""
import numpy as np
t = np.array([0, 2, 4, 6, 8, 10, 12, 15, 18, 22.])
CA = np.array([24.06, 19.78, 16.16, 13.07, 10.90,
               8.89, 7.19, 5.43, 4.01, 2.69])
v = np.array([1, 1.179, 1.327, 1.451, 1.546,
              1.632, 1.697, 1.779, 1.837, 1.892])
C0, nub = 24.06, 1                  # A -> 2R from pure A
cdiff = lambda t, y: np.gradient(y, t)[1:-1]
XA = (v - 1)/nub                    # Eq. (4.11), n0 = nA0
for G in [np.log(CA[0]/CA), -np.log(1 - XA)]:
    print('integral:     k = %.4f' % ((t @ G)/(t @ t)))
r1, C1 = -cdiff(t, CA), CA[1:-1]
r2 = C0/nub*cdiff(t, np.log(v))      # Eq. (4.14)
C2 = (C0*(1 - XA)/v)[1:-1]           # CA = nA/V
for r, C in [(r1, C1), (r2, C2)]:
    n = np.polyfit(np.log(C), np.log(r), 1)[0]
    print('differential: n = %.3f, k(n=1) = %.4f'
          % (n, (C @ r)/(C @ C)))
