"""Example 6.2 - Product distribution in a semibatch reactor.
From Reactions to Reactors, Chapter 6. Python version of the listing (a MATLAB twin is in ex_6_2.m).
"""
# A + B -> R, r1 = k1 CA CB;  2B -> S, r2 = k2 CB^2
import numpy as np
from scipy.integrate import solve_ivp
k1, k2 = 2.0, 2.0                 # m3/(kmol h)
CBf, nBtot = 4.0, 2.0             # kmol/m3, kmol of B to add
def rhs(t, y, tf):
    nA, nB, nR, nS, V = y
    vf = nBtot/CBf/tf if t < tf else 0.0   # feed, m3/h
    CA, CB = nA/V, nB/V
    r1, r2 = k1*CA*CB, k2*CB**2
    return [-r1*V, vf*CBf - r1*V - 2*r2*V, r1*V, r2*V, vf]
for tf in [1.0, 2.0, 4.0]:        # addition time, h
    s = solve_ivp(rhs, (0, 8), [2, 0, 0, 0, 1], args=(tf,),
                  max_step=0.01, rtol=1e-9)
    print('feed in %g h: Y_R = %.2f' % (tf, s.y[2, -1]/2))
# batch: all of B at t = 0 (V = 1.5 m3)
s = solve_ivp(rhs, (0, 8), [2, 2, 0, 0, 1.5], args=(0.0,),
              rtol=1e-9)
print('batch:       Y_R = %.2f' % (s.y[2, -1]/2))
