"""Problem 6.2.

The reactions A → R, r1=k1CA, and A → S, r2=k2CA1/2, with k1 = 0.40 min−1 and k2 = 0.20 mol1/2 L−1/2
min−1, take place in the liquid phase with CA0 = 1.0 mol L−1. Which reactor gives the higher fractional yield of R? Compute the yield of R at 80% conversion in a CSTR and in a PFR.

From Reactions to Reactors, Chapter 6; the solution is in Appendix A4.
Writes fig_A4_12.png (Figure A4.12) in this folder.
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
print('P2: r1 = 0.40 CA, r2 = 0.20 CA^0.5, CA0 = 1, X = 0.8')
k1, k2 = 0.40, 0.20; phi = lambda C: k1 * C / (k1 * C + k2 * np.sqrt(C)); Cf = 0.2
YC = phi(Cf) * 0.8; YP = quad(phi, Cf, 1)[0]
tauC = 0.8 / (k1 * Cf + k2 * np.sqrt(Cf)); tauP = quad(lambda C: 1 / (k1 * C + k2 * np.sqrt(C)), Cf, 1)[0]
print(f'  CSTR Y_R = {YC:.3f} (tau = {tauC:.2f} min); PFR Y_R = {YP:.3f} (tau = {tauP:.2f} min)')

# ---- details of the written solution and Figure A4.12
res = {}
# P2
phi = lambda C: 1 / (1 + 0.5 / np.sqrt(C))
C = np.linspace(0.01, 1, 300); fig, ax = plt.subplots(figsize=(2.9, 2.0))
ax.plot(C, phi(C), 'k-', lw=1); m = C >= 0.2; ax.fill_between(C[m], 0, phi(C[m]), color='#dddddd')
ax.plot([0.2, 1, 1, 0.2, 0.2], [0, 0, phi(0.2), phi(0.2), 0], 'k--', lw=0.8)
ax.set_xlim(0, 1.02); ax.set_ylim(0, 0.75); ax.set_xlabel(r'$C_\mathrm{A}$ (mol L$^{-1}$)'); ax.set_ylabel(r'$\varphi_\mathrm{R}$')
ax.text(0.6, 0.2, 'CSTR: dashed rectangle', ha='center', fontsize=7.5); ax.text(0.03, 0.69, 'PFR: whole shaded area', fontsize=7.5)
save(fig, 'fig_A4_12.png')
res['P2'] = dict(phi02=phi(0.2), phi1=phi(1.0), YC=phi(0.2) * 0.8, YP=quad(phi, 0.2, 1)[0], tauC=0.8 / (0.4 * 0.2 + 0.2 * np.sqrt(0.2)),
                 tauP=quad(lambda c: 1 / (0.4 * c + 0.2 * np.sqrt(c)), 0.2, 1)[0])
for a, v in res.items():
    print(a, v)
