"""Problem 5.1.

The first-order liquid-phase reaction A → R, with k = 0.20 h−1, is carried out batchwise with CA0 =
1.5 kmol m−3 and a dead time of 1.0 h per batch. Compute the volume needed to produce 50 kmol of R
per day at 95% conversion. Find the reaction time that maximizes the productivity, and the
corresponding conversion and volume.

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
Writes fig_A4_9.png (Figure A4.9) in this folder.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
out = {}
print('P1: batch, first order, k = 0.20 1/h, CA0 = 1.5, t_d = 1 h, 50 kmol R/day')
k, C0, td, P = 0.20, 1.5, 1.0, 50.0
def V_of(t): X = 1 - np.exp(-k * t); return P / (24 / (t + td)) / (C0 * X), X
t95 = np.log(20) / k; V95, _ = V_of(t95)
topt = brentq(lambda t: np.exp(k * t) - 1 - k * (t + td), 0.1, 50); Vo, Xo = V_of(topt)
print(f'  X = 0.95: t = {t95:.2f} h, cycle {t95+td:.2f} h, {24/(t95+td):.2f} batches/day, V = {V95:.1f} m3')
print(f'  optimum productivity: t = {topt:.2f} h, X = {Xo:.3f}, V = {Vo:.1f} m3')
out['P1'] = dict(t95=t95, V=V95, topt=topt, Xopt=Xo, Vopt=Vo)

# ---- details of the written solution and Figure A4.9
res = {}
# P1
k, td, CA0, P = 0.20, 1.0, 1.5, 50.
def size(t):
    X = 1 - np.exp(-k * t); nb = 24 / (t + td); return X, nb, P / nb / (CA0 * X)
t95 = np.log(20) / k; X, nb, V = size(t95)
topt = brentq(lambda t: np.exp(k * t) - 1 - k * (t + td), 0.1, 50); Xo, nbo, Vo = size(topt)
res['P1'] = dict(t95=t95, nb95=nb, V95=V, nR95=P / nb, topt=topt, Xo=Xo, nbo=nbo, Vo=Vo, nRo=P / nbo, prod95=CA0 * 0.95 / (t95 + td), prodo=CA0 * Xo / (topt + td))
tt = np.linspace(0, 16, 300); fig, ax = plt.subplots(figsize=(2.9, 2.1))
ax.plot(tt, 1 - np.exp(-k * tt), 'k-', lw=1); ax.plot([-td, topt + 3], [0, Xo / (topt + td) * (topt + 3 + td)], 'k--', lw=0.8)
ax.plot([topt], [Xo], 'ko', ms=4); ax.plot([t95], [0.95], 'ko', ms=4, mfc='white'); ax.plot([-td], [0], 'k^', ms=4, mfc='white')
ax.annotate('optimum', (topt, Xo), (4.5, 0.3), fontsize=7.5, arrowprops=dict(arrowstyle='-', lw=0.5, color=MUTED))
ax.annotate('$X_\\mathrm{A}$ = 0.95', (t95, 0.95), (9.5, 0.75), fontsize=7.5, arrowprops=dict(arrowstyle='-', lw=0.5, color=MUTED))
ax.set_xlim(-1.5, 16.5); ax.set_ylim(0, 1.05); ax.set_xlabel('$t_\\mathrm{r}$ (h)'); ax.set_ylabel('$X_\\mathrm{A}$')
save(fig, 'fig_A4_9.png')
for a, v in res.items():
    print(a, v)
