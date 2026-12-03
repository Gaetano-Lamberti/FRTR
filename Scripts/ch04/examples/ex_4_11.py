"""Example 4.11 - Second-order reaction with one reactant.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_11.m).
"""
import numpy as np
t = np.array([0, 2, 4, 6, 8, 10, 14, 18, 24, 30.])
CA = np.array([24.06, 20.26, 17.40, 15.12, 13.68,
               12.30, 10.20, 8.86, 7.31, 6.22])
v = np.array([1, .914, .850, .802, .759,
              .732, .683, .654, .621, .600])
C0, eps = 24.06, -0.5                # 2A -> R: nu = -1
cdiff = lambda t, y: np.gradient(y, t)[1:-1]
G1 = 0.5*(1/CA - 1/C0)               # Eq. (4.31)
X = 2*(1 - v)                        # conversion of A
G2 = ((1+eps)*X/(1-X) + eps*np.log(1-X))/(2*C0)
for G in [G1, G2]:                   # Eq. (4.32)
    print('integral:     k = %.4g' % ((t @ G)/(t @ t)))
r1, C1 = -0.5*cdiff(t, CA), CA[1:-1] # r = -(1/2) dCA/dt
r2 = -C0*cdiff(t, np.log(v))         # Eq. (4.14), nu=-1
C2 = (C0*(1 - X)/v)[1:-1]
for r, C in [(r1, C1), (r2, C2)]:
    n = np.polyfit(np.log(C), np.log(r), 1)[0]
    print('differential: n = %.2f, k(n=2) = %.4g'
          % (n, (C**2 @ r)/(C**2 @ C**2)))
