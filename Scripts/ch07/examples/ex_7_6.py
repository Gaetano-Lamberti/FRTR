"""Example 7.6 - Temperature and yield in the series–parallel system.
From Reactions to Reactors, Chapter 7. Python version of the listing (a MATLAB twin is in ex_7_6.m).
"""
import numpy as np
from scipy.integrate import solve_ivp
R, Tref = 8.314, 315.0
kref, Ea = [0.689, 1.71], [18.6e3, 30.4e3]   # Example 4.22
for T in [280, 300, 330, 360]:
    k1, k2 = [kr*np.exp(-E/R*(1/T - 1/Tref)) for kr, E in zip(kref, Ea)]
    def f(tau, C):                           # Eq. (4.44)
        r1, r2 = k1*C[0]*C[1], k2*C[2]**2
        return [-r1, -r1 + r2, r1 - 2*r2]
    tg = np.linspace(0, 20, 20001)
    s = solve_ivp(f, (0, 20), [1, 1, 0], t_eval=tg, rtol=1e-10)
    i = np.argmax(s.y[2])
    print('T = %d K: CC,max = %.3f mol/L at tau = %.2f min'
          % (T, s.y[2, i], tg[i]))
