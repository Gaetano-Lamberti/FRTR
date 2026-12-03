"""Example 4.17 - Autocatalytic reaction.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_17.m).
"""
import numpy as np
t = np.array([0, 2, 4, 6, 7, 8, 9, 10, 12, 14, 17, 20.])
CA = np.array([1.000, .969, .879, .713, .599, .466,
               .342, .237, .099, .037, .011, .005])
CA0, CR0 = 1.00, 0.02; C0 = CA0 + CR0       # invariant
CR = C0 - CA
G = np.log(CA0*CR/(CA*CR0))/C0              # Eq. (4.39)
k = (t @ G)/(t @ t)
r = -np.gradient(CA, t)[1:-1]               # differential
x = (CA*CR)[1:-1]
kd = (x @ r)/(x @ x)
print('integral: k = %.3f, differential: k = %.3f' % (k, kd))
print('t_max = %.1f min' % (np.log(CA0/CR0)/(C0*kd)))
