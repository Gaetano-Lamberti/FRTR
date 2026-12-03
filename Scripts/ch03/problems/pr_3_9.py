"""Problem 3.9.

Using the data of Example 3.8, plot lnKC computed from the kinetic parameters and from Eq. (1.15)
between 300 and 800 K, and discuss the difference.

From Reactions to Reactors, Chapter 3; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
from scipy.optimize import fsolve
warnings.filterwarnings('ignore')
R = 8.314

print('P9: H2 + I2 = 2 HI, ln KC from kinetics vs Eq. (1.15)')
dH0, dS0 = -9.48e3, 21.81; cp = dict(H2=28.84, I2=36.90, HI=29.16)   # J/(mol K), ideal gas at 298 K (assumed constant)
dCp = 2 * cp['HI'] - cp['H2'] - cp['I2']
print(f'  dCp = {dCp:.2f} J/(mol K)')
for T in (300, 400, 500, 600, 700, 800):
    lnK_kin = -dH0 / (R * T) + dS0 / R                     # = ln(kf/kb) with Arrhenius parameters of Example 3.8
    dH = dH0 + dCp * (T - 298.15); dS = dS0 + dCp * np.log(T / 298.15)
    lnK = -(dH - T * dS) / (R * T)
    print(f'  T = {T}: ln KC (kinetics) = {lnK_kin:.3f} (KC = {np.exp(lnK_kin):.1f}); ln KC (Eq. 1.15) = {lnK:.3f} (KC = {np.exp(lnK):.1f})')

# Figure A4.1: ln KC from the kinetic parameters and from Eq. (1.15)

dH0 = -9480.; dS0 = 21.81; dCp = 2 * 29.16 - 28.84 - 36.90; T0 = 298.15
T = np.linspace(300, 800, 101)
lnk = dS0 / R - dH0 / (R * T)
lnt = (dS0 + dCp * np.log(T / T0)) / R - (dH0 + dCp * (T - T0)) / (R * T)
fig, ax = plt.subplots(figsize=(2.9, 2.1))
ax.plot(1000 / T, lnk, 'k-', lw=1, label='kinetic parameters')
ax.plot(1000 / T, lnt, 'k--', lw=1, label='Eq. (1.15)')
ax.plot([1000 / 700], [np.log(54)], 'ko', ms=4, mfc='white'); ax.annotate('measured, 700 K', (1000 / 700, np.log(54)), (1.6, 3.85), fontsize=7.5)
ax.set_xlabel(r'$1000/T$ (K$^{-1}$)'); ax.set_ylabel(r'$\ln K_C$'); ax.legend(frameon=False, fontsize=7.5, loc='upper left')
save(fig, 'fig_A4_1.png')
