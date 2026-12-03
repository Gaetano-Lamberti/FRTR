"""Problem 5.10.

Repeat Example 5.7 with the same amount of B fed over 2 h instead of 1 h. Compute the conversion at
2 and 3 h and the maximum value of rV, and comment on the effect of the feed rate.

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
Writes fig_A4_11.png (Figure A4.11) in this folder.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
print('P10: Example 5.7 with B fed over 2 h')
k7, vf, CBf, tf = 2.0, 0.25, 4.0, 2.0
def sb(t, y):
    nA, nB, V = y; f = vf if t < tf else 0.0; rr = k7 * nA * nB / V**2
    return [-rr * V, f * CBf - rr * V, f]
ts = np.linspace(0, 3, 3001); s = solve_ivp(sb, (0, 3), [2, 0, 1], t_eval=ts, rtol=1e-10, atol=1e-12, max_step=0.002)
rV = k7 * s.y[0] * s.y[1] / s.y[2]
print(f'  X_A(2 h) = {1-s.y[0][2000]/2:.3f}, X_A(3 h) = {1-s.y[0][-1]/2:.3f}, max rV = {rV.max():.2f} kmol/h at t = {ts[np.argmax(rV)]:.2f} h')

# ---- details of the written solution and Figure A4.11
res = {}
# P10 semibatch
kk = 2.0
def sb(tf, tend=3.0):
    vf = 0.5 / tf; nBf = 4.0 * vf
    def rhs(t, y):
        nA, nB, V = y; feed = t < tf; rV = kk * nA * nB / V
        return [-rV, (nBf if feed else 0) - rV, vf if feed else 0]
    s = solve_ivp(rhs, (0, tend), [2.0, 0, 1.0], max_step=0.002, dense_output=True, rtol=1e-9, atol=1e-12)
    return s
out = {}
for tf in (1.0, 2.0):
    s = sb(tf); t = np.linspace(0, 3, 3001); nA, nB, V = s.sol(t); rV = kk * nA * nB / V; XA = 1 - nA / 2
    i = np.argmax(rV); out[tf] = dict(t=t, XA=XA, CB=nB / V, rV=rV)
    res[f'P10_{tf:.0f}'] = dict(X1=float(XA[1000]), X2=float(XA[2000]), X3=float(XA[-1]), rVmax=float(rV[i]), trVmax=float(t[i]), CBmax=float((nB / V).max()), tCBmax=float(t[np.argmax(nB / V)]))
# Euler with dt = 0.05 for tf = 2
dt = 0.05; nA, nB, V = 2.0, 0.0, 1.0; tf = 2.0
for n in range(int(3 / dt)):
    t = n * dt; feed = t < tf - 1e-9; rV = kk * nA * nB / V
    nA, nB, V = nA - dt * rV, nB + dt * ((1.0 if feed else 0) - rV), V + dt * (0.25 if feed else 0)
res['P10_euler'] = dict(X3=1 - nA / 2)
# batch reference
res['P10_batch'] = dict(rV0=kk * 2 * 2 / 1.5)
fig, ax = plt.subplots(1, 2, figsize=(4.6, 1.9))
for tf, ls in ((1.0, '--'), (2.0, '-')):
    d = out[tf]; ax[0].plot(d['t'], d['XA'], 'k' + ls, lw=1, label=f'feed in {tf:.0f} h'); ax[1].plot(d['t'], d['rV'], 'k' + ls, lw=1)
ax[0].set_xlabel('$t$ (h)'); ax[0].set_ylabel('$X_\\mathrm{A}$'); ax[0].legend(frameon=False, fontsize=7.5); ax[0].set_title('(a)', fontsize=8.5)
ax[1].set_xlabel('$t$ (h)'); ax[1].set_ylabel('$rV$ (kmol h$^{-1}$)'); ax[1].set_title('(b)', fontsize=8.5)
fig.tight_layout(); save(fig, 'fig_A4_11.png')
for a, v in res.items():
    print(a, v)
