"""Problem 7.8.

In Example 7.5, compute the maximum potential temperature rise for a feed time of 4 h, and the
corresponding duration of the operation.

From Reactions to Reactors, Chapter 7; the solution is in Appendix A4.
Writes fig_A4_19.png (Figure A4.19) in this folder.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import numpy as np, json

# ---- results
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
print('P8: semibatch of Example 7.5 with the feed over 4 h')
kk, dH, rcp, tf = 2.0, 150e3, 4000.0, 4.0
def sb(t, y):
    nA, nB, V = y; fe = 0.5 / tf if t < tf else 0; r_ = kk * nA * nB / V
    return [-r_, fe * 4 - r_, fe]
s = solve_ivp(sb, (0, 6), [2, 0, 1], t_eval=np.linspace(0, 6, 1201), rtol=1e-10, atol=1e-12, max_step=0.005)
dTacc = dH * np.minimum(s.y[0], s.y[1]) / (rcp * s.y[2]); i = np.argmax(dTacc)
print(f'  max dT_acc = {dTacc[i]:.1f} K at t = {s.t[i]:.2f} h; X_A at end of feed = {1-np.interp(tf, s.t, s.y[0])/2:.3f}, at 6 h = {1-s.y[0][-1]/2:.3f}')

# ---- details of the written solution and Figure A4.19
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P8
kk, dH, rcp = 2.0, 150e3, 4000.0
fig, ax = plt.subplots(figsize=(2.9, 2.1)); out8 = {}
for tf, ls in ((1, ':'), (2, '--'), (4, '-')):
    def sb(t, y):
        nA, nB, V = y; fe = 0.5 / tf if t < tf else 0; r_ = kk * nA * nB / V
        return [-r_, fe * 4 - r_, fe]
    tt = np.linspace(0, 10, 5001); s = solve_ivp(sb, (0, 10), [2, 0, 1], t_eval=tt, rtol=1e-10, atol=1e-12, max_step=0.005)
    dTa = dH * np.minimum(s.y[0], s.y[1]) / (rcp * s.y[2]); XA = 1 - s.y[0] / 2; i = np.argmax(dTa)
    out8[tf] = dict(max=dTa[i], tmax=tt[i], Xend=float(np.interp(tf, tt, XA)), t90=float(np.interp(0.90, XA, tt)), t95=float(np.interp(0.95, XA, tt)))
    ax.plot(tt, dTa, 'k' + ls, lw=1, label=f'semibatch, {tf} h')
tb = np.linspace(0, 10, 500); C0 = 2 / 1.5; Cb = C0 / (1 + kk * C0 * tb); ax.plot(tb, dH * Cb / rcp, color='#888888', lw=1, label='batch')
out8['batch'] = dict(max=dH * C0 / rcp, t90=9 / (kk * C0), t95=19 / (kk * C0))
ax.set_xlim(0, 7); ax.set_xlabel('$t$ (h)'); ax.set_ylabel('$\\Delta T_\\mathrm{acc}$ (K)'); ax.legend(frameon=False, fontsize=7)
save(fig, 'fig_A4_19.png'); res['P8'] = {str(a): v for a, v in out8.items()}
for a, v in res.items():
    print(a, v)
