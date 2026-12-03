"""Problem 6.6.

Compute the yield of R obtained with two equal CSTRs in series for the reactions of Example 6.3, at
the total space time that maximizes it, and compare it with one CSTR and with the PFR.

From Reactions to Reactors, Chapter 6; the solution is in Appendix A4.
Writes fig_A4_14.png (Figure A4.14) in this folder.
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
print('P6: two equal CSTRs, k1 = 0.2, k2 = 0.1 (Example 6.3)')
k1, k2 = 0.2, 0.1
def two(tau_tot):
    t = tau_tot / 2; a1 = 1 / (1 + k1 * t); r1 = k1 * t * a1 / (1 + k2 * t)
    a2 = a1 / (1 + k1 * t); r2 = (r1 + k1 * t * a2) / (1 + k2 * t); return r2
res = minimize_scalar(lambda t: -two(t), bounds=(0.1, 50), method='bounded')
print(f'  tau_tot,opt = {res.x:.2f} min, C_R,max/C_A0 = {two(res.x):.3f} (1 CSTR {1/(np.sqrt(k2/k1)+1)**2:.3f}, PFR {(k1/k2)**(k2/(k2-k1)):.3f})')

# ---- details of the written solution and Figure A4.14
res = {}
# P6
k1, k2 = 0.2, 0.1
def two(t):
    a = t / 2; CA1 = 1 / (1 + k1 * a); CR1 = k1 * a * CA1 / (1 + k2 * a); CA2 = CA1 / (1 + k1 * a); CR2 = (CR1 + k1 * a * CA2) / (1 + k2 * a); return CA1, CR1, CA2, CR2
o = minimize_scalar(lambda t: -two(t)[3], bounds=(0.5, 30), method='bounded'); CA1, CR1, CA2, CR2 = two(o.x)
res['P6'] = dict(tau=o.x, CA1=CA1, CR1=CR1, CA2=CA2, CR2=CR2, X=1 - CA2)
tt = np.linspace(0.01, 25, 400); one = k1 * tt / ((1 + k1 * tt) * (1 + k2 * tt)); pfr = k1 / (k2 - k1) * (np.exp(-k1 * tt) - np.exp(-k2 * tt))
fig, ax = plt.subplots(figsize=(2.9, 2.0)); ax.plot(tt, pfr, 'k-', lw=1, label='PFR'); ax.plot(tt, [two(t)[3] for t in tt], 'k--', lw=1, label='2 CSTRs'); ax.plot(tt, one, 'k:', lw=1.2, label='1 CSTR')
ax.set_xlabel(r'$\tau$ (total, min)'); ax.set_ylabel(r'$C_\mathrm{R}/C_\mathrm{A0}$'); ax.legend(frameon=False, fontsize=7.5); save(fig, 'fig_A4_14.png')
for a, v in res.items():
    print(a, v)
