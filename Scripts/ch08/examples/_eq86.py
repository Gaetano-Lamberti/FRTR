"""Case 8.6: equilibrium composition of the Sabatier system (reactions 1 and 3 independent). Helper module."""
import numpy as np
from scipy.optimize import brentq
from _thermo86 import K, NU
F0d = np.array([11.2, 45.92, 0, 0, 0, 88.8])
def equil(T, P=5.0, F0=F0d):
    K1, K3 = K(0, T), K(2, T)
    def F_of(x1, x3): return F0 + NU[0] * x1 + NU[2] * x3
    def x3_of(x1):  # CO from the RWGS equilibrium
        hi = min(F0[0] - x1, F0[1] - 4 * x1) * (1 - 1e-12)
        g = lambda x3: np.log(F_of(x1, x3)[2] * F_of(x1, x3)[4]) - np.log(K3 * F_of(x1, x3)[0] * F_of(x1, x3)[1])
        lo = -min(F0[2], F0[4] + 2 * x1) * (1 - 1e-12) + 1e-14
        return brentq(g, lo, hi)
    def h(x1):
        x3 = x3_of(x1); F = F_of(x1, x3); p = P * F / F.sum()
        return np.log(p[3] * p[4]**2) - np.log(K1 * p[0] * p[1]**4)
    hi = min(F0[0], F0[1] / 4) * (1 - 1e-9)
    x1 = brentq(h, 1e-9, hi - 1e-6, xtol=1e-14); x3 = x3_of(x1); F = F_of(x1, x3)
    return F, 1 - F[0] / F0[0]
