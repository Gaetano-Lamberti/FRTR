"""Example 6.1 - Parallel reactions of different orders.
From Reactions to Reactors, Chapter 6. Python version of the listing (a MATLAB twin is in ex_6_1.m).
"""
import numpy as np
from scipy.integrate import quad
k1, k2 = 0.50, 0.50               # 1/min, L/(mol min)
v0, CA0, X = 10.0, 1.0, 0.90      # L/min, mol/L
r1 = lambda C: k1*C               # A -> R (desired)
r2 = lambda C: k2*C**2            # A -> S
phi = lambda C: r1(C)/(r1(C) + r2(C))     # Eq. (6.16)
Cf = CA0*(1 - X)
# CSTR: everything at the outlet, Eq. (6.13)
PhiC = phi(Cf)
tauC = (CA0 - Cf)/(r1(Cf) + r2(Cf))
# PFR: average of phi along the reactor, Eq. (6.12)
PhiP = quad(phi, Cf, CA0)[0]/(CA0 - Cf)
tauP = quad(lambda C: 1/(r1(C) + r2(C)), Cf, CA0)[0]
for lab, Phi, tau in [('CSTR', PhiC, tauC), ('PFR ', PhiP, tauP)]:
    print('%s: Phi = %.3f, Y = %.3f, S = %.1f, tau = %.2f min, V = %.0f L'
          % (lab, Phi, Phi*X, Phi/(1 - Phi), tau, v0*tau))   # S = Phi/(1 - Phi): one by-product
C0d = 0.20                        # diluted feed, PFR
print('PFR, CA0 = 0.2: Phi = %.2f'
      % (quad(phi, 0.1*C0d, C0d)[0]/(0.9*C0d)))
