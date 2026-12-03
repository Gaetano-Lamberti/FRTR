"""Example 7.1 - Adiabatic reactors for an exothermic reaction.
From Reactions to Reactors, Chapter 7. Python version of the listing (a MATLAB twin is in ex_7_1.m).
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
R, Ea, k300 = 8.314, 70e3, 0.010   # J/(mol K), J/mol, 1/min
dH, CA0, rcp = -150.0, 2.0, 4.0    # kJ/mol, mol/L, kJ/(L K)
T0, X = 300.0, 0.90
k = lambda T: k300*np.exp(-Ea/R*(1/T - 1/300))
dTad = -dH*CA0/rcp                 # Eq. (7.4)
T = lambda X: T0 + dTad*X          # adiabatic line
f = lambda X: 1/(k(T(X))*(1 - X))  # 1/(-rA/CA0)
print('dTad = %.0f K, T(0.9) = %.1f K' % (dTad, T(X)))
print('isothermal batch: t = %.0f min' % (np.log(10)/k(T0)))
print('adiabatic batch/PFR: t = %.1f min' % quad(f, 0, X)[0])
print('adiabatic CSTR: tau = %.1f min' % (X*f(X)))
Xm = minimize_scalar(f, bounds=(0, 0.99), method='bounded').x  # min of 1/r
t1, t2 = Xm*f(Xm), quad(f, Xm, X)[0]
print('CSTR to X = %.2f (%.1f min) + PFR (%.1f min) = %.1f min'
      % (Xm, t1, t2, t1 + t2))
