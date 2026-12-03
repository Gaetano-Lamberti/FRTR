"""Example 5.6 - Reactors for an autocatalytic reaction.
From Reactions to Reactors, Chapter 5. Python version of the listing (a MATLAB twin is in ex_5_6.m).
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
k, CA0, Xf = 0.50, 1.00, 0.90     # L/(mol min), mol/L
r = lambda X: k*CA0**2*X*(1 - X)  # CR = CA0 X, pure A feed
I = lambda X1, X2: CA0*quad(lambda x: 1/r(x), X1, X2)[0]
print('(a) CSTR:        tau = %.1f min' % (CA0*Xf/r(Xf)))
t1 = CA0*0.5/r(0.5)               # CSTR to the maximum rate
t2 = I(0.5, Xf)                   # then PFR
print('(b) CSTR + PFR:  tau = %.2f + %.2f = %.1f min'
      % (t1, t2, t1 + t2))
tau = lambda R: (R + 1)*I(R/(R + 1)*Xf, Xf)   # Eq. (5.13)
for R in [0.05, 0.2, 0.5, 1, 2]:
    print('    R = %4.2f: tau = %.2f min' % (R, tau(R)))
o = minimize_scalar(tau, bounds=(0.01, 10), method='bounded')
X1 = o.x/(o.x + 1)*Xf
print('(c) R_opt = %.2f, tau = %.1f min, X_A1 = %.2f'
      % (o.x, o.fun, X1))
print('    1/r inlet = %.1f, mean = %.1f L min/mol'
      % (1/r(X1), I(X1, Xf)/CA0/(Xf - X1)))
