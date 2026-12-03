"""Example 5.1 - Sizing a batch reactor.
From Reactions to Reactors, Chapter 5. Python version of the listing (a MATLAB twin is in ex_5_1.m).
"""
import numpy as np
k, CA0 = 1.0, 2.0                 # m3/(kmol h), kmol/m3
td, nR_day = 1.5, 100.0           # dead time h, kmol R/day
a = k*CA0                         # 1/h
def size(X):
    tr = X/(1 - X)/a              # Table 4.3: X/(1-X) = a t
    nb = 24/(tr + td)             # batches per day
    V = nR_day/nb/(CA0*X)         # nR = CA0 X V per batch
    P = CA0*X/(tr + td)           # productivity, Eq. (5.7)
    return tr, nb, V, P
print('(a) tr = %.2f h, %.1f batches/d, V = %.1f m3, '
      'P = %.2f kmol/(m3 h)' % size(0.90))
tr = np.sqrt(td/a)                # optimum: a tr^2 = td
X = a*tr/(1 + a*tr)
print('(b) X = %.3f: tr = %.2f h, %.1f batches/d, '
      'V = %.1f m3, P = %.2f' % ((X,) + size(X)))
