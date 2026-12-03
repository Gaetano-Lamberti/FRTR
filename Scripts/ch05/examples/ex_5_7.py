"""Example 5.7 - Semibatch reactor with slow addition of a reactant.
From Reactions to Reactors, Chapter 5. Python version of the listing (a MATLAB twin is in ex_5_7.m).
"""
import numpy as np
from scipy.integrate import solve_ivp
k, vf, CBf, tf = 2.0, 0.50, 4.0, 1.0   # m3/(kmol h), m3/h, kmol/m3, h
def semibatch(t, y):                   # Eqs. (5.14)
    nA, nB, V = y
    feed = vf if t < tf else 0.0
    rV = k*nA*nB/V                     # r V = k CA CB V
    return [-rV, feed*CBf - rV, feed]
y0 = [2.0, 0.0, 1.0]                   # kmol A, kmol B, m3
s = solve_ivp(semibatch, (0, 3), y0, max_step=0.005,
              t_eval=[1, 3], rtol=1e-9)
print('semibatch: XA(1 h) = %.2f, XA(3 h) = %.3f'
      % tuple(1 - s.y[0]/2))
for dt in [0.05, 0.025]:               # Euler, as in the spreadsheet
    y, t = np.array(y0), 0.0
    for i in range(round(3/dt)):
        y = y + dt*np.array(semibatch(t, y)); t += dt
    print('  Euler dt = %.3f h: XA(3 h) = %.3f' % (dt, 1 - y[0]/2))
def batch(t, y):                       # all mixed at t = 0, 1.5 m3
    rV = k*y[0]*y[1]/1.5
    return [-rV, -rV]
b = solve_ivp(batch, (0, 3), [2.0, 2.0], t_eval=[1, 3], rtol=1e-9)
print('batch:     XA(1 h) = %.2f, XA(3 h) = %.2f'
      % tuple(1 - b.y[0]/2))
t = np.linspace(0, 3, 601)
s = solve_ivp(semibatch, (0, 3), y0, t_eval=t, max_step=0.005)
print('max rV: semibatch %.1f, batch %.1f kmol/h'
      % ((k*s.y[0]*s.y[1]/s.y[2]).max(), k*2*2/1.5))
