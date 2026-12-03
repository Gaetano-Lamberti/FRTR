"""Problem 7.7.

Repeat Example 7.4 with β = 0.40 min−1 (a tube of half the diameter). How does the sensitivity
change?

From Reactions to Reactors, Chapter 7; the solution is in Appendix A4.
Writes fig_A4_18.png (Figure A4.18) in this folder.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import numpy as np, json

# ---- results
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
print('P7: cooled PFR, beta = 0.40 1/min (Example 7.4 with beta = 0.20)')
for Tc in (300, 310, 315, 318, 325):
    f = lambda t, y: [k(y[1]) * (1 - y[0]), 75 * k(y[1]) * (1 - y[0]) - 0.40 * (y[1] - Tc)]
    s = solve_ivp(f, (0, 200), [0, Tc], max_step=0.1, rtol=1e-9, atol=1e-12, dense_output=True)
    print(f'  Tc = {Tc}: hot spot {s.y[1].max()-Tc:.1f} K above Tc, X(100 min) = {s.sol(100)[0]:.3f}')

# ---- details of the written solution and Figure A4.18
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P7: hot spot vs Tc for beta = 0.2 and 0.4
def pfr(Tc, beta, tend=200):
    f = lambda t, y: [k(y[1]) * (1 - y[0]), 75 * k(y[1]) * (1 - y[0]) - beta * (y[1] - Tc)]
    return solve_ivp(f, (0, tend), [0, Tc], max_step=0.05, rtol=1e-9, atol=1e-12, dense_output=True)
Tcs = np.arange(295, 331, 1.0); hs = {}
for b in (0.2, 0.4):
    hs[b] = [pfr(T, b).y[1].max() - T for T in Tcs]
res['P7'] = {f'b{b}': {int(T): round(h, 1) for T, h in zip(Tcs, hs[b]) if int(T) in (300, 305, 310, 315, 318, 320, 325)} for b in hs}
res['P7']['X100_04'] = {int(T): round(float(pfr(T, 0.4).sol(100)[0]), 3) for T in (300, 310, 315, 318, 325)}
fig, ax = plt.subplots(figsize=(2.9, 2.1))
ax.plot(Tcs, hs[0.2], 'k--', lw=1, label='$\\beta$ = 0.20 min$^{-1}$ (Example 7.4)'); ax.plot(Tcs, hs[0.4], 'k-', lw=1, label='$\\beta$ = 0.40 min$^{-1}$')
ax.set_xlabel('$T_\\mathrm{c} = T_0$ (K)'); ax.set_ylabel('$T_\\mathrm{max} - T_\\mathrm{c}$ (K)'); ax.legend(frameon=False, fontsize=7, loc='upper left')
save(fig, 'fig_A4_18.png')
for a, v in res.items():
    print(a, v)
