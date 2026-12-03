"""Example 7.4 - Hot spot and parametric sensitivity.
From Reactions to Reactors, Chapter 7. Python version of the listing (a MATLAB twin is in ex_7_4.m).
"""
import numpy as np
from scipy.integrate import solve_ivp
R, Ea, k300 = 8.314, 70e3, 0.010
dTad, beta = 75.0, 0.20            # K, Ua/(rho cp) in 1/min
k = lambda T: k300*np.exp(-Ea/R*(1/T - 1/300))
def pfr(tau, y, Tc):               # Eqs. (7.7)
    X, T = y
    r = k(T)*(1 - X)               # -rA/CA0
    return [r, dTad*r - beta*(T - Tc)]
for Tc in [300, 305, 310, 315, 318]:
    s = solve_ivp(pfr, (0, 200), [0, Tc], args=(Tc,), max_step=0.1,
                  rtol=1e-9, dense_output=True)
    i = np.argmax(s.y[1])
    print('Tc = %d K: hot spot +%4.1f K at tau = %5.1f min, '
          'X(100 min) = %.2f' % (Tc, s.y[1, i] - Tc, s.t[i],
                                 s.sol(100)[0]))
