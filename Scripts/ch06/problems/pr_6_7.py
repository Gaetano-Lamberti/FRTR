"""Problem 6.7.

Repeat Example 6.4 at 330 K, with the rate constants of Example 4.20.

From Reactions to Reactors, Chapter 6; the solution is in Appendix A4.
Writes fig_A4_15.png (Figure A4.15) in this folder.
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
print('P7: Example 6.4 at 330 K (k1 = 0.952, k2 = 2.90 L/(mol min))')
K1, K2 = 0.952, 2.90
def f(t, y):
    a, b, c = y; r1 = K1 * a * b; r2 = K2 * c * c; return [-r1, -r1 + r2, r1 - 2 * r2]
ts = np.linspace(0, 10, 20001); s = solve_ivp(f, (0, 10), [1, 1, 0], t_eval=ts, rtol=1e-11, atol=1e-13); i = np.argmax(s.y[2])
print(f'  PFR tau_opt = {ts[i]:.2f} min, C_C,max = {s.y[2][i]:.3f} mol/L, X_A = {1-s.y[0][i]:.2f}')
def cstr(tau):
    F = lambda x: [1 - x[0] - tau * K1 * x[0] * x[1], 1 - x[1] - tau * (K1 * x[0] * x[1] - K2 * x[2]**2), -x[2] + tau * (K1 * x[0] * x[1] - 2 * K2 * x[2]**2)]
    return fsolve(F, [0.6, 0.7, 0.2], xtol=1e-12)
r = minimize_scalar(lambda t: -cstr(t)[2], bounds=(0.1, 5), method='bounded'); c = cstr(r.x)
print(f'  CSTR tau_opt = {r.x:.2f} min, C_C,max = {c[2]:.3f} mol/L, X_A = {1-c[0]:.2f}')

# ---- details of the written solution and Figure A4.15
res = {}
# P7
def pfr7(K1, K2):
    f = lambda t, y: [-K1 * y[0] * y[1], -K1 * y[0] * y[1] + K2 * y[2]**2, K1 * y[0] * y[1] - 2 * K2 * y[2]**2]
    ts = np.linspace(0, 6, 6001); s = solve_ivp(f, (0, 6), [1, 1, 0], t_eval=ts, rtol=1e-11, atol=1e-13); return ts, s.y
def cstr7(K1, K2, tau, g=(0.6, 0.7, 0.2)):
    F = lambda x: [1 - x[0] - tau * K1 * x[0] * x[1], 1 - x[1] - tau * (K1 * x[0] * x[1] - K2 * x[2]**2), -x[2] + tau * (K1 * x[0] * x[1] - 2 * K2 * x[2]**2)]
    return fsolve(F, g, xtol=1e-12)
fig, ax = plt.subplots(figsize=(2.9, 2.0)); taus = np.linspace(0.02, 6, 300)
for (K1, K2, T), ls in (((0.483, 0.959, 300), '-'), ((0.952, 2.90, 330), '--')):
    ts, y = pfr7(K1, K2); i = np.argmax(y[2]); g = (0.98, 0.98, 0.02); cc = []
    for t in taus: g = cstr7(K1, K2, t, g); cc.append(g[2])
    cc = np.array(cc); j = np.argmax(cc); oc = minimize_scalar(lambda t: -cstr7(K1, K2, t)[2], bounds=(0.1, 5), method='bounded'); c = cstr7(K1, K2, oc.x)
    res[f'P7_{T}'] = dict(tauP=ts[i], CCP=y[2][i], XP=1 - y[0][i], CBP=y[1][i], tauC=oc.x, CCC=c[2], XC=1 - c[0])
    ax.plot(ts, y[2], 'k' + ls, lw=1, label=f'PFR, {T} K'); ax.plot(taus, cc, color='#888888', ls=ls, lw=1, label=f'CSTR, {T} K')
    ax.plot([ts[i]], [y[2][i]], 'ko', ms=3.5); ax.plot([oc.x], [c[2]], 'o', color='#888888', ms=3.5)
ax.set_xlabel(r'$\tau$ (min)'); ax.set_ylabel(r'$C_\mathrm{C}$ (mol L$^{-1}$)'); ax.legend(frameon=False, fontsize=6.8, loc='upper right'); ax.set_ylim(0, 0.34)
save(fig, 'fig_A4_15.png')
for a, v in res.items():
    print(a, v)
