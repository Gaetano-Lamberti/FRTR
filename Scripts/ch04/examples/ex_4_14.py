"""Example 4.14 - Reversible first-order reaction.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_14.m).
"""
import numpy as np
t = np.array([0, 1, 2, 3, 4, 6, 8, 10, 13, 16, 20.])
CA = np.array([24.06, 20.68, 18.21, 15.80, 13.94, 11.51,
               9.74, 8.36, 7.30, 7.03, 6.24])
CA0, KC = 24.06, 3.0
xi = CA0 - CA; xie = KC/(1 + KC)*CA0        # xi/V
ok = xi/xie < 0.98                          # drop last point
G = -np.log(1 - xi[ok]/xie)                 # (4.36)
s = (t[ok] @ G)/(t[ok] @ t[ok])             # kf + kb
print('integral:     kf = %.3f, kb = %.3f'
      % (s*KC/(1 + KC), s/(1 + KC)))
r = -np.gradient(CA, t)[1:-1]               # differential
X = np.column_stack([CA[1:-1], -xi[1:-1]])  # r = kf CA - kb CR
kf, kb = np.linalg.lstsq(X, r, rcond=None)[0]
print('differential: kf = %.3f, kb = %.3f, KC = %.2f'
      % (kf, kb, kf/kb))
