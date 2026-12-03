"""Example A3.1 - Steady states of an adiabatic CSTR by the Newton-Raphson method (data of Example 7.3).
From Reactions to Reactors, Appendix A3 (Numerical Methods)."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from rc_common import *

k300, Ea, dTad, tau, T0 = 0.010, 70e3, 75.0, 10.0, 290.0
k = lambda T: k300 * np.exp(-Ea / R * (1 / T - 1 / 300))
f = lambda T: dTad * k(T) * tau / (1 + k(T) * tau) - (T - T0)                    # generation - removal
fp = lambda T: dTad * tau * k(T) * Ea / (R * T**2) / (1 + k(T) * tau)**2 - 1      # derivative
for T in (300.0, 370.0, 330.0):                                                  # first guesses
    print('first guess %.0f K' % T)
    for n in range(6):
        print('  n = %d  T = %9.4f  f = %10.5f  f\' = %8.4f' % (n, T, f(T), fp(T)))
        T = T - f(T) / fp(T)                                                     # Eq. (A3.1)
    print('  steady state: T = %.2f K, X = %.3f' % (T, (T - T0) / dTad))
