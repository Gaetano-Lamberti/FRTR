"""Problem 4.12.

Using a spreadsheet or a short program, repeat the Monte Carlo comparison of Example 4.21 with the
standard deviation of the measured concentrations halved and doubled. How does the advantage of the
one-step method change?

From Reactions to Reactors, Chapter 4; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy import stats
import json

res = {}
def reg0(x, y):  # through the origin
    b = (x @ y) / (x @ x); e = y - b * x; s2 = e @ e / (len(x) - 1); se = np.sqrt(s2 / (x @ x))
    R2 = 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean())); return b, se, R2
def mreg(X, y):
    b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b; dof = len(y) - X.shape[1]; s2 = e @ e / dof
    cov = s2 * np.linalg.inv(X.T @ X); return b, np.sqrt(np.diag(cov)), cov, dof, 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))

import numpy as np
from scipy.optimize import least_squares
R = 8.314
Ts = np.array([310., 320., 330., 340., 350.]); Ea = 85000.; Tr = 330.; kr = 0.050
ktrue = kr * np.exp(-Ea / R * (1 / Ts - 1 / Tr)); CA0 = 1.0
TT = [np.array([2, 5, 10, 15, 20, 30, 45, 60.])] * len(Ts)
def gen(seed, sig):
    rng = np.random.default_rng(seed)
    return [np.round(np.clip(CA0 * np.exp(-k * t) + rng.normal(0, sig, t.size), 0, None), 3) for k, t in zip(ktrue, TT)]
def twostep(C, excl=0.05):
    ks = []
    for t, c in zip(TT, C):
        m = c > excl; y = np.log(CA0 / c[m]); x = t[m]; ks.append((x @ y) / (x @ x))
    b = np.polyfit(1 / Ts, np.log(ks), 1); return -b[0] * R
def onestep(C):
    def res(p):
        return np.concatenate([CA0 * np.exp(-np.exp(p[0]) * np.exp(-p[1] * 1000 / R * (1 / T - 1 / Tr)) * t) - c for T, t, c in zip(Ts, TT, C)])
    return least_squares(res, [np.log(0.03), 60.], method='lm').x[1] * 1000
out = {}
for sig in (0.01, 0.02, 0.04):
    A = np.array([twostep(gen(s, sig)) for s in range(1000)]) / 1000
    B = np.array([onestep(gen(s, sig)) for s in range(1000)]) / 1000
    out[f'two{sig}'] = A; out[f'one{sig}'] = B
    print(f'sigma = {sig}: two-step {A.mean():.1f} +/- {A.std():.1f} (below 75: {np.mean(A<75)*100:.1f}%); one-step {B.mean():.1f} +/- {B.std():.1f} (below 75: {np.mean(B<75)*100:.1f}%)', flush=True)
M = out
# histograms (Figure A4.8)
fig, ax = plt.subplots(1, 3, figsize=(4.6, 1.7), sharey=True); bins = np.arange(60, 101, 1.5)
for a_, sig, lab in zip(ax, (0.01, 0.02, 0.04), ('(a)', '(b)', '(c)')):
    A = np.clip(M[f'two{sig}'], 60.1, None); B = M[f'one{sig}']
    a_.hist(A, bins, color='#bbbbbb', ec='#888888', lw=0.3, label='two-step'); a_.hist(B, bins, histtype='step', color='k', lw=0.9, label='one-step')
    a_.axvline(85, color='k', ls=':', lw=0.8); a_.set_title(f'{lab} $\\sigma$ = {sig} mol L$^{{-1}}$', fontsize=8); a_.set_xlabel(r'$E_\mathrm{a}$ (kJ mol$^{-1}$)')
ax[0].set_ylabel('count'); ax[0].legend(frameon=False, fontsize=6.5, loc='center left'); fig.tight_layout(); save(fig, 'fig_A4_8.png')
for a, v in res.items():
    print(a, v)
