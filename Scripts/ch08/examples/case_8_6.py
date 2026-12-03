"""Case study 8.6 - Sabatier methanation of a treated flue gas: isothermal pseudo-homogeneous PFR with the M5
LHHW kinetics (Celoria et al. 2025, _m5T.py), equilibrium (_eq86.py), frozen-denominator comparison, heat to be
removed, temperature scan, two stages with intermediate water condensation, Euler check.
All the numbers of Section 8.6. Takes about a minute.
From Reactions to Reactors, Chapter 8."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from _m5T import *
from _eq86 import equil
from _thermo86 import dH, cp, SP

out = {}
T = 598.0; pr = par(T)
out['K598'] = pr[2]; out['dH298'] = [dH(j, 298.15) for j in range(3)]; out['dH598'] = [dH(j, T) for j in range(3)]
p_in = P * F0 / F0.sum(); out['p_in'] = p_in; out['D2_in'] = rates(F0 + 1e-12, T, False, pr)[1]
out['k_app'] = [k / out['D2_in'] for k in pr[0]]
Fe, Xe = equil(T); out['eq'] = dict(X=Xe, F=Fe, y=Fe / Fe.sum(), YCH4=Fe[3] / 11.2)
res, prof = {}, {}
for lab, fr in (('M5', False), ('frozen', True)):
    s = pfr(T, fr, 1e6)
    W = np.geomspace(1e-2, 1e6, 6000); F = s.sol(W); X = 1 - F[0] / F0[0]; y = F / F.sum(0)
    W90 = W_for(s, 0.90); F90 = s.sol(W90)
    i = np.argmax(y[2])
    res[lab] = dict(W={X_: W_for(s, X_) for X_ in (0.1, 0.3, 0.5, 0.7, 0.8, 0.85, 0.9, 0.95)}, W90=W90, F90=F90 * 3.6, y90=F90 / F90.sum(),
                    YCH4_90=F90[3] / F0[0], SCH4_90=F90[3] / (F0[0] - F90[0]), yCOmax=y[2, i], W_COmax=W[i], X_COmax=X[i], nCOmax=F[2, i] * 3.6,
                    sel_CO_90=F90[2] / (F0[0] - F90[0]))
    prof[lab] = dict(W=W, F=F, X=X)
    if lab == 'M5':
        D2 = np.array([rates(F[:, j], T, False, pr)[1] for j in range(0, 6000, 10)])
        D2prof = dict(W=W[::10], X=X[::10], D2=D2)
        # contributions to the denominator at 90 %
        p = P * F90 / F90.sum(); k, Ka, Kj = pr
        out['den90'] = dict(H2=np.sqrt(Ka['H2'] * p[1]), CO=Ka['CO'] * p[2], H2O=Ka['H2O'] * p[4] / p[1], CH4=Ka['CH4'] * p[3], p=p)
        out['Q90'] = dict(Q1K1=p[3] * p[4]**2 / (p[0] * p[1]**4) / Kj[0], Q3K3=p[2] * p[4] / (p[0] * p[1]) / Kj[2])
out['res'] = res

if __name__ == '__main__':
    # heat to be removed in the isothermal reactor at 90 %
    F90 = res['M5']['F90'] / 3.6
    Hin = sum(n * H(s_, T) for n, s_ in zip(F0, SP)); Hout = sum(n * H(s_, T) for n, s_ in zip(F90, SP))
    out['Q_iso90'] = Hout - Hin
    out['ncp_in'] = sum(n * cp(s_, T) for n, s_ in zip(F0, SP))
    out['dTad90'] = -(Hout - Hin) / out['ncp_in']
    # temperature sensitivity
    out['Tscan'] = {TT: dict(Xe=equil(TT)[1], W50=W_for(pfr(TT), 0.5), W80=W_for(pfr(TT), 0.8), W90=W_for(pfr(TT), 0.9)) for TT in (573, 598, 623, 648, 673)}
    # two stages with intermediate water condensation (313 K)
    s1 = pfr(673.0); W1 = W_for(s1, 0.80); F1 = s1.sol(W1)
    yw = 7.38 / 500; nd = F1.sum() - F1[4]; F2 = F1.copy(); F2[4] = yw / (1 - yw) * nd
    st2 = {}
    for TT in (598.0, 623.0):
        s2 = pfr(TT, F0_=F2, Wend=1e9); W = np.geomspace(1e-3, 1e9, 9000); X = 1 - s2.sol(W)[0] / F0[0]
        st2[TT] = dict(Xinf=X[-1], W90=float(np.interp(0.9, X, W)), W95=float(np.interp(0.95, X, W)))
    out['twostage'] = dict(W1=W1, F1=F1 * 3.6, water_removed=(F1[4] - F2[4]) * 3.6, stage2=st2)
    # Euler check (spreadsheet) on the M5 model at 598 K: steps in W up to 284 kg (X = 0.5)
    def euler_W(Wend, N):
        h = Wend / N; F = F0 + np.array([0, 0, 1e-12, 1e-12, 1e-12, 0])
        for _ in range(N): F = F + h * (NU.T @ rates(F, T, False, pr)[0])
        return 1 - F[0] / F0[0]
    out['euler_W284'] = {N: euler_W(284.17, N) for N in (10, 50, 200, 1000)}
    header('Case study 8.6 - Sabatier methanation')
    for kk, vv in out.items():
        print(kk, vv)
