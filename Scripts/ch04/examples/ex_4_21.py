"""Example 4.21 - Activation energy from runs at five temperatures.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_21.m).
"""
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import t as student
R, Tref = 8.314, 330.0
T = np.array([310, 320, 330, 340, 350.])
t = np.array([0, 2, 5, 10, 15, 20, 30, 45, 60.])
C = np.array([                           # CA, one row per T
 [1, .981, .970, .939, .872, .898, .774, .707, .634],
 [1, .971, .936, .834, .772, .689, .577, .390, .349],
 [1, .902, .752, .592, .446, .354, .205, .070, .057],
 [1, .757, .532, .296, .176, .034, .049, .006, .007],
 [1, .550, .224, .057, .010, .027, .000, .000, .004]])
# two-step: k per run (CA > 0.05), then ln k vs 1/T
k = []
for c in C:
    ok = c > 0.05; G = -np.log(c[ok])
    k.append((t[ok] @ G)/(t[ok] @ t[ok]))
b, a = np.polyfit(1/T, np.log(k), 1)
print('k =', np.round(k, 5), ' Ea = %.1f kJ/mol' % (-b*R/1e3))
# one-step: CA = exp(-k(T) t) fitted to all the data
def res(p):                              # p = [kref, Ea]
    kT = p[0]*np.exp(-p[1]/R*(1/T - 1/Tref))
    return (np.exp(-np.outer(kT, t[1:])) - C[:, 1:]).ravel()
fit = least_squares(res, [0.05, 8e4], x_scale=[0.01, 1e4],
                    method='lm')
J = fit.jac; s2 = 2*fit.cost/(J.size//2 - 2)
se = np.sqrt(np.diag(s2*np.linalg.inv(J.T @ J)))
tq = student.ppf(0.975, J.shape[0] - 2)
print('one-step: kref = %.4f, Ea = %.1f +- %.1f kJ/mol'
      % (fit.x[0], fit.x[1]/1e3, tq*se[1]/1e3))
