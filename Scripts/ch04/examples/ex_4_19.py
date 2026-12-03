"""Example 4.19 - Reactions in parallel.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_19.m).
"""
import numpy as np
t = np.array([0, 2, 4, 6, 8, 10, 13, 16, 20, 25, 30.])
CA = np.array([1, .783, .619, .484, .384, .311, .212,
               .150, .088, .046, .030])
CR = np.array([0, .146, .252, .343, .408, .475, .523,
               .570, .605, .642, .650])
CS = np.array([0, .073, .127, .162, .210, .243, .273,
               .286, .301, .320, .316])
ok = CA > 0.05
G = np.log(1/CA[ok])                        # Eq. (4.42)
s = (t[ok] @ G)/(t[ok] @ t[ok])             # k1 + k2
q = (CS @ CR)/(CS @ CS)                     # k1/k2, (4.43)
k2 = s/(1 + q); k1 = s - k2
print('k1+k2 = %.4f, k1/k2 = %.2f' % (s, q))
print('k1 = %.4f, k2 = %.4f 1/min' % (k1, k2))
print('max |CA+CR+CS-1| =', abs(CA + CR + CS - 1).max())
