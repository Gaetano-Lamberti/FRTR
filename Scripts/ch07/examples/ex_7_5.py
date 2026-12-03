"""Example 7.5 - Accumulation in a semibatch reactor.
From Reactions to Reactors, Chapter 7. Python version of the listing (a MATLAB twin is in ex_7_5.m).
"""
import numpy as np
from scipy.integrate import solve_ivp
k, dH, rcp = 2.0, 150e3, 4000.0    # m3/(kmol h), kJ/kmol, kJ/(m3 K)
def sb(t, y, tf):                  # Example 5.7, B fed in tf hours
    nA, nB, V = y
    vf = 0.5/tf if t < tf else 0.0
    rV = k*nA*nB/V
    return [-rV, 4.0*vf - rV, vf]
t = np.linspace(0, 3, 601)
print('batch: dTacc(0) = %.0f K' % (dH*min(2, 2)/(rcp*1.5)))
for tf in [1.0, 2.0]:
    s = solve_ivp(sb, (0, 3), [2, 0, 1], args=(tf,), t_eval=t,
                  max_step=0.005, rtol=1e-10)
    nA, nB, V = s.y
    dTacc = dH*np.minimum(nA, nB)/(rcp*V)    # Eq. (7.8)
    i = np.argmax(dTacc)
    print('feed in %g h: max dTacc = %.0f K at t = %.2f h'
          % (tf, dTacc[i], t[i]))
