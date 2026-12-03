"""Problem 7.2.

For an endothermic reaction with ΔTad = −40 K, sketch the adiabatic line and the Levenspiel plot
along it, and explain why the adiabatic reactor slows down as the conversion increases.

From Reactions to Reactors, Chapter 7; the solution is in Appendix A4.
Writes fig_A4_16.png (Figure A4.16) in this folder.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import numpy as np, json

print('Problem 7.2 is a discussion: the solution is in Appendix A4; this script draws the figure of the solution.')

# ---- details of the written solution and Figure A4.16
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P2 illustrative: first order, k(350) = 0.10 1/min, Ea = 70 kJ/mol, T0 = 350 K, dTad = -40 K
k2 = lambda T: 0.10 * np.exp(-70e3 / R * (1 / T - 1 / 350))
X = np.linspace(0, 0.95, 300); T = 350 - 40 * X
fig, ax = plt.subplots(1, 2, figsize=(4.6, 1.9))
ax[0].plot(X, T, 'k-', lw=1); ax[0].set_xlabel('$X_\\mathrm{A}$'); ax[0].set_ylabel('$T$ (K)'); ax[0].set_title('(a) adiabatic line', fontsize=8.5)
ax[1].plot(X, 1 / (k2(T) * (1 - X)), 'k-', lw=1, label='adiabatic'); ax[1].plot(X, 1 / (k2(350) * (1 - X)), 'k--', lw=0.9, label='isothermal, 350 K')
ax[1].set_xlabel('$X_\\mathrm{A}$'); ax[1].set_ylabel('$C_\\mathrm{A0}/(-r_\\mathrm{A})$ (min)'); ax[1].set_title('(b) Levenspiel plot', fontsize=8.5); ax[1].legend(frameon=False, fontsize=7); ax[1].set_ylim(0, 300)
fig.tight_layout(); save(fig, 'fig_A4_16.png')
res['P2'] = dict(tad90=quad(lambda x: 1 / (k2(350 - 40 * x) * (1 - x)), 0, 0.9)[0], tiso90=np.log(10) / 0.1, kratio=k2(314) / k2(350))
for a, v in res.items():
    print(a, v)
