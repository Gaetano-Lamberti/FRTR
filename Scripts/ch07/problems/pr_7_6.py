"""Problem 7.6.

A CSTR with cooling (κ = 1, Tc = 300 K) is used for the reaction of Example 7.1 with τ = 10 min and
T0 = 300 K. Find the steady states and discuss the effect of the cooling on the multiplicity.

From Reactions to Reactors, Chapter 7; the solution is in Appendix A4.
Writes fig_A4_17.png (Figure A4.17) in this folder.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import numpy as np, json

# ---- results
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
print('P6: cooled CSTR, kappa = 1, Tc = 300 K, tau = 10 min, T0 = 300 K')
kap, tau = 1.0, 10.0
F = lambda T: 75 * k(T) * tau / (1 + k(T) * tau) - (1 + kap) * T + 300 + kap * 300
Tg = np.linspace(300, 400, 40001); v = F(Tg); idx = np.where(np.diff(np.sign(v)))[0]
for i in idx:
    T = brentq(F, Tg[i], Tg[i + 1]); print(f'  steady state: T = {T:.1f} K, X = {k(T)*tau/(1+k(T)*tau):.3f}')

# ---- details of the written solution and Figure A4.17
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P6
def roots(tau, T0=300., dTad=75., kap=0., Tc=300.):
    F = lambda T: dTad * k(T) * tau / (1 + k(T) * tau) - (T - T0) - kap * (T - Tc)
    Tg = np.linspace(min(T0, Tc) - 5, T0 + dTad + 5, 20001); v = F(Tg); i = np.where(np.diff(np.sign(v)))[0]
    return [brentq(F, Tg[j], Tg[j + 1]) for j in i]
kaps = np.arange(0, 3.0, 0.005); nn = [len(roots(10, kap=x)) for x in kaps]; Ts = [roots(10, kap=x) for x in kaps]
m3 = np.array(nn) >= 3
res['P6'] = dict(states=roots(10, kap=1.0), X=[k(T) * 10 / (1 + k(T) * 10) for T in roots(10, kap=1.0)],
                 kap3=[kaps[m3].min(), kaps[m3].max()] if m3.any() else None, adiab=roots(10, kap=0.0),
                 high_only_below=kaps[np.array([len(r) == 1 and r[0] > 340 for r in Ts])].max())
TT = np.linspace(295, 380, 400); G = 75 * k(TT) * 10 / (1 + k(TT) * 10)
fig, ax = plt.subplots(figsize=(2.9, 2.1)); ax.plot(TT, G, 'k-', lw=1, label='$G(T)$')
ax.plot(TT, TT - 300, 'k--', lw=0.9, label='$R(T)$, $\\kappa$ = 0'); ax.plot(TT, 2 * (TT - 300), 'k:', lw=1.1, label='$R(T)$, $\\kappa$ = 1')
for T in roots(10, kap=1.0): ax.plot([T], [2 * (T - 300)], 'ko', ms=4, mfc='white')
for T in roots(10, kap=0.0): ax.plot([T], [T - 300], 'ko', ms=4)
ax.set_ylim(0, 80); ax.set_xlabel('$T$ (K)'); ax.set_ylabel('$G$, $R$ (K)'); ax.legend(frameon=False, fontsize=7, loc='lower right')
save(fig, 'fig_A4_17.png')
for a, v in res.items():
    print(a, v)
