"""Problem 6.8.

In Example 6.2, compute the concentration of B in the vessel at the end of the addition for the
three addition times, and explain the trend of the yield.

From Reactions to Reactors, Chapter 6; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize_scalar, fsolve
import numpy as np, json
from scipy.integrate import solve_ivp, quad
from scipy.optimize import fsolve, minimize_scalar

# ---- results
print('P8: Example 6.2, C_B at the end of the addition')
ka = kb = 2.0
def sb(t, y, tf, vf):
    nA, nB, nR, nS, V = y; fe = vf if t < tf else 0; CA, CB = nA / V, nB / V
    return [-ka * CA * CB * V, fe * 4.0 - ka * CA * CB * V - 2 * kb * CB**2 * V, ka * CA * CB * V, kb * CB**2 * V, fe]
for tf in (1, 2, 4):
    s1 = solve_ivp(sb, (0, tf), [2, 0, 0, 0, 1], args=(tf, 0.5 / tf), rtol=1e-10, atol=1e-12, max_step=0.01)
    s2 = solve_ivp(sb, (0, 8), [2, 0, 0, 0, 1], args=(tf, 0.5 / tf), rtol=1e-10, atol=1e-12, max_step=0.01)
    print(f'  t_add = {tf} h: C_B(end of addition) = {s1.y[1,-1]/s1.y[4,-1]:.2f} kmol/m3, final Y_R = {s2.y[2,-1]/2:.3f}')

# ---- details of the written solution
res = {}
# P8
ka = kb = 2.0
def sb(t, y, tf, vf):
    nA, nB, nR, nS, V = y; fe = vf if t < tf else 0; CA, CB = nA / V, nB / V
    return [-ka * CA * CB * V, fe * 4.0 - ka * CA * CB * V - 2 * kb * CB**2 * V, ka * CA * CB * V, kb * CB**2 * V, fe]
for tf in (1, 2, 4):
    s = solve_ivp(sb, (0, 10), [2, 0, 0, 0, 1], args=(tf, 0.5 / tf), rtol=1e-10, atol=1e-12, max_step=0.005, dense_output=True)
    e = s.sol(tf); tq = np.linspace(0, tf, 2001); y = s.sol(tq); CB = y[1] / y[4]
    res[f'P8_{tf}'] = dict(CBend=e[1] / e[4], CAend=e[0] / e[4], CBmax=CB.max(), YR=s.y[2, -1] / 2, BtoS=2 * s.y[3, -1] / 2.0)
# batch
s = solve_ivp(sb, (0, 50), [2, 2, 0, 0, 1.5], args=(0, 0), rtol=1e-10, atol=1e-12); res['P8_batch'] = dict(CB0=2 / 1.5, YR=s.y[2, -1] / 2, BtoS=2 * s.y[3, -1] / 2)
for a, v in res.items():
    print(a, v)
