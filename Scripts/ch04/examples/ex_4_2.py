"""Example 4.2 - Following a gas-phase decomposition by the total pressure.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_2.m).
"""
import numpy as np
t = np.array([0, 5, 10, 15, 20, 30, 40, 60])         # min
p = np.array([8.00, 9.59, 11.03, 12.32, 13.49, 15.48, 17.09, 19.46]) * 1e3  # Pa
R, T = 8.314, 428.0
nuA, nubar = -1, 2                  # A -> 2R + S
xiV = (p - p[0]) / (nubar * R * T)  # Eq. (4.4), mol/m3
CA0 = p[0] / (R * T)
CA = CA0 + nuA * xiV                # Eq. (4.5)
XA = -nuA * xiV / CA0               # Eq. (4.3)
for row in zip(t, xiV, CA, XA):
    print('%4.0f  %6.3f  %6.3f  %6.3f' % row)
