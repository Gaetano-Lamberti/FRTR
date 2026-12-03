"""Example 7.3 - Steady states of an adiabatic CSTR.
From Reactions to Reactors, Chapter 7. Python version of the listing (a MATLAB twin is in ex_7_3.m).
"""
import numpy as np
from scipy.optimize import brentq
R, Ea, k300 = 8.314, 70e3, 0.010
dTad, tau = 75.0, 10.0             # K, min
k = lambda T: k300*np.exp(-Ea/R*(1/T - 1/300))
G = lambda T: dTad*k(T)*tau/(1 + k(T)*tau)   # heat generation, (7.6)
def steady_states(T0):
    F = lambda T: G(T) - (T - T0)            # removal: T - T0
    Tg = np.linspace(T0, T0 + dTad + 1, 4001)
    i = np.where(np.diff(np.sign(F(Tg))))[0] # sign changes
    return [brentq(F, Tg[j], Tg[j + 1]) for j in i]
for T0 in [280, 290, 300]:
    Ts = steady_states(T0)
    print('T0 = %d K:' % T0, ', '.join('%.1f K (X = %.3f)'
          % (T, (T - T0)/dTad) for T in Ts))
T0g = np.arange(270, 330, 0.1)
multi = [T0 for T0 in T0g if len(steady_states(T0)) == 3]
print('three steady states for T0 = %.0f-%.0f K'
      % (min(multi), max(multi)))
