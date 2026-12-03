"""Example 4.3 - Rates by finite differences.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_3.m).
"""
import numpy as np
t  = np.array([0, .5, 1, 1.5, 2, 3, 4, 6, 8, 10])
CA = np.array([1, .806, .663, .571, .493, .381, .287, .173, .107, .065])
CB = np.array([1, .811, .711, .640, .598, .552, .530, .498, .480, .477])
bw = -np.diff(CA) / np.diff(t)          # backward, at t[1:]
fw = bw.copy()                          # forward,  at t[:-1]
dm, dp = t[1:-1] - t[:-2], t[2:] - t[1:-1]
ce = (dp * bw[:-1] + dm * fw[1:]) / (dm + dp)   # Eq. (4.8)
k1 = ce / (CA[1:-1] * CB[1:-1])
print('centered:', ce.round(3))
print('k1      :', k1.round(2), ' mean', k1.mean().round(3))
