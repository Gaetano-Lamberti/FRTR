# Case study 8.1 - two CSTRs in series: equal volumes and minimum total volume
from hi_data import *
from scipy.optimize import minimize_scalar
tot = lambda x1: x1/r(x1) + (X - x1)/r(X)    # (V1 + V2)/nA0, Eq. (8.6)
x1 = brentq(lambda x1: x1/r(x1) - (X - x1)/r(X), 0.01, X - 0.01)   # Eq. (8.5)
t1 = CA0*x1/r(x1)
print('equal:   X1 = %.3f, tau1 = tau2 = %.2f h, V = 2 x %.1f = %.1f m3'
      % (x1, t1, v0*t1, 2*v0*t1))
x1 = minimize_scalar(tot, bounds=(0.01, X - 0.01), method='bounded').x   # Solver
t1, t2 = CA0*x1/r(x1), CA0*(X - x1)/r(X)
print('minimum: X1 = %.3f, tau = %.2f + %.2f h, V = %.1f + %.1f = %.1f m3'
      % (x1, t1, t2, v0*t1, v0*t2, v0*(t1 + t2)))
h = 1e-5; slope = (1/r(x1 + h) - 1/r(x1 - h))/(2*h)   # check of Eq. (8.7)
print('slope at M = %.2f, slope of NL = %.2f m3 h/mol' % (slope, (1/r(X) - 1/r(x1))/x1))
