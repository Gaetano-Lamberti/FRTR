"""Example 5.4 - Cascade of stirred tanks.
From Reactions to Reactors, Chapter 5. Python version of the listing (a MATLAB twin is in ex_5_4.m).
"""
import numpy as np
X = 0.90
ktP = np.log(1/(1 - X))           # PFR
for N in [1, 2, 3, 4, 5, 10]:
    kt = N*((1 - X)**(-1/N) - 1)  # Eq. (5.12) solved for k tau
    print('N = %2d: k tau = %.2f, ratio to PFR = %.2f'
          % (N, kt, kt/ktP))
print('PFR:    k tau = %.2f' % ktP)
