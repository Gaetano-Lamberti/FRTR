"""Example 6.4 - Optimal reactor for the series–parallel system.
From Reactions to Reactors, Chapter 6. Python version of the listing (a MATLAB twin is in ex_6_4.m).
"""
# R1: A + B -> C, r1 = k1 CA CB;  R2: 2C -> B + D, r2 = k2 CC^2
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, minimize_scalar
k1, k2 = 0.483, 0.959             # L/(mol min), 300 K
def rates(C):
    return k1*C[0]*C[1], k2*C[2]**2
def pfr(tau, C):                  # Eq. (4.44), constant density
    r1, r2 = rates(C)
    return [-r1, -r1 + r2, r1 - 2*r2]
t = np.linspace(0, 10, 2001)
s = solve_ivp(pfr, (0, 10), [1, 1, 0], t_eval=t, rtol=1e-10)
i = np.argmax(s.y[2])
print('PFR:  tau = %.2f min, CC = %.3f, XA = %.2f'
      % (t[i], s.y[2, i], 1 - s.y[0, i]))
def cstr(tau):                    # Eq. (6.2), residuals
    F = lambda C: np.array([1 - C[0], 1 - C[1], -C[2]]) + \
        tau*np.array(pfr(0, C))
    return fsolve(F, [0.5, 0.6, 0.2], xtol=1e-12)
o = minimize_scalar(lambda tau: -cstr(tau)[2], bounds=(0.1, 10),
                    method='bounded')
C = cstr(o.x)
print('CSTR: tau = %.2f min, CC = %.3f, XA = %.2f'
      % (o.x, C[2], 1 - C[0]))
for dt in [0.1, 0.05]:            # Euler, as in the spreadsheet
    C = np.array([1.0, 1.0, 0.0])
    for _ in range(round(1.5/dt)):
        C = C + dt*np.array(pfr(0, C))
    print('Euler dt = %.2f: CC(1.5 min) = %.3f' % (dt, C[2]))
