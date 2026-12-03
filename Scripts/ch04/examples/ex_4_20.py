"""Example 4.20 - Reactions in series–parallel.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_20.m).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
t = np.array([0, .5, 1, 1.5, 2, 3, 4, 6, 8, 10])
data = {300: [[1,.806,.663,.571,.493,.381,.287,.173,.107,.065],
              [1,.811,.711,.640,.598,.552,.530,.498,.480,.477],
              [0,.185,.258,.293,.292,.263,.231,.178,.140,.121]],
        330: [[1,.679,.498,.359,.280,.170,.103,.039,.018,.009],
              [1,.711,.631,.579,.554,.515,.506,.481,.473,.487],
              [0,.245,.241,.218,.187,.144,.116,.073,.052,.041]]}
def model(k):                       # Eqs. (4.44)
    def f(_, C):
        r1, r2 = k[0]*C[0]*C[1], k[1]*C[2]**2
        return [-r1, -r1 + r2, r1 - 2*r2]
    s = solve_ivp(f, (0, 10), [1, 1, 0], t_eval=t,
                  method='LSODA', rtol=1e-8, atol=1e-10)
    return s.y
for T, C in data.items():
    C = np.array(C)
    res = lambda k: (model(k) - C)[:, 1:].ravel()
    fit = least_squares(res, [0.5, 1.0], method='lm')
    J = fit.jac; s2 = 2*fit.cost/(J.shape[0] - 2)
    hw = 2.06*np.sqrt(np.diag(s2*np.linalg.inv(J.T @ J)))
    print(T, 'K: k1 = %.3f+-%.3f, k2 = %.3f+-%.3f'
          % (fit.x[0], hw[0], fit.x[1], hw[1]))
