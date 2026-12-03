"""Case study 8.3 - Chlorination of propylene: Cl2 + C3H6 -> C3H5Cl + HCl (1), Cl2 + C3H6 -> C3H6Cl2 (2).
Adiabatic and cooled PFR (20 m tube, D = 2 in), adiabatic and cooled spherical CSTR of the same volume,
and CSTR volumes for 90 and 99% conversion of chlorine. All the numbers of Section 8.3 and Table 8.3.
From Reactions to Reactors, Chapter 8."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
import json

P = 2.0                                                    # bar
k10, E1, k20, E2 = 8.936e5, 63266., 50.752, 15956.
dH1, dH2 = -111790., -184220.
nA0 = 2.144e-2; nB0 = 3 * nA0; n0 = nA0 + nB0
cp = dict(A=36.0, B=105.9, C=30.1, D=117.2, E=128.5)     # Cl2, C3H6, HCl, allyl chloride, dichloropropane
T0 = Tw = 473.15; D = 0.0508; U = 28.38; S = np.pi * D**2 / 4; a = 4 / D
def ncp(X1, X2):
    return (nA0 * (1 - X1 - X2) * cp['A'] + (nB0 - nA0 * (X1 + X2)) * cp['B'] + nA0 * X1 * (cp['C'] + cp['D']) + nA0 * X2 * cp['E'])
def rates(T, X1, X2):
    n = n0 - nA0 * X2; yA = nA0 * (1 - X1 - X2) / n; yB = (nB0 - nA0 * (X1 + X2)) / n
    k1 = k10 * np.exp(-E1 / (R * T)); k2 = k20 * np.exp(-E2 / (R * T))
    return k1 * P**2 * yA * yB, k2 * P**2 * yA * yB
def Tof(Q, X1, X2):  # enthalpy balance with dH at T0 and constant cp
    return T0 + (nA0 * X1 * (-dH1) + nA0 * X2 * (-dH2) + Q) / ncp(X1, X2)
def pfr(cool, L=20.0, npts=2001):
    def f(z, y):
        X1, X2, Q = y; T = Tof(Q, X1, X2); r1, r2 = rates(T, X1, X2)
        return [r1 * S / nA0, r2 * S / nA0, (U * a * (Tw - T) * S if cool else 0.0)]
    z = np.linspace(0, L, npts)
    s = solve_ivp(f, (0, L), [0, 0, 0], t_eval=z, method='LSODA', rtol=1e-9, atol=1e-12, max_step=0.005)
    X1, X2, Q = s.y; T = Tof(Q, X1, X2)
    return z, X1, X2, T
# CSTR: unknowns X1, X2, T ; spherical vessel
def cstr_res(x, V, cool):
    X1, X2, T = x; r1, r2 = rates(T, X1, X2)
    As = (36 * np.pi)**(1 / 3) * V**(2 / 3)
    Q = U * As * (Tw - T) if cool else 0.0
    return [X1 - r1 * V / nA0, X2 - r2 * V / nA0, T - Tof(Q, X1, X2)]
def cstr_all(V, cool):
    sols = []
    for Tg in np.linspace(474, 900, 60):
        for Xg in (0.01, 0.3, 0.6, 0.95):
            r1, r2 = rates(Tg, 0.1, 0.1); f1 = r1 / (r1 + r2)     # guess of the split from the rate ratio
            x, info, ier, msg = fsolve(cstr_res, [Xg * f1, Xg * (1 - f1), Tg], args=(V, cool), full_output=True, xtol=1e-12)
            if ier == 1 and 0 <= x[0] <= 1 and 0 <= x[1] <= 1 and x[0] + x[1] <= 1 + 1e-9 and max(abs(np.array(cstr_res(x, V, cool)))) < 1e-8:
                if not any(abs(x[2] - s[2]) < 0.05 for s in sols): sols.append(list(x))
    return sorted(sols, key=lambda s: s[2])
def cstr_V_for_X(Xt, cool=False):
    """CSTR volume for a given conversion of Cl2 (upper branch): unknowns V, X1, T with X2 = Xt - X1"""
    def F(v):
        V, X1, T = v; X2 = Xt - X1; r1, r2 = rates(T, X1, X2)
        As = (36 * np.pi)**(1 / 3) * abs(V)**(2 / 3); Q = U * As * (Tw - T) if cool else 0
        return [X1 - r1 * V / nA0, X2 - r2 * V / nA0, T - Tof(Q, X1, X2)]
    for Tg in (700, 800, 850):
        x, info, ier, msg = fsolve(F, [1e-3, 0.6, Tg], full_output=True, xtol=1e-12)
        if ier == 1: return x

if __name__ == '__main__':
    header('Case study 8.3 - chlorination of propylene')
    res = {}
    for lab, cool in (('ad', False), ('cool', True)):
        z, X1, X2, T = pfr(cool); X = X1 + X2; Phi = np.where(X > 1e-9, X1 / np.maximum(X, 1e-12), np.nan)
        i = np.nanargmax(Phi[1:]) + 1
        zat = lambda x: float(np.interp(x, X, z)) if X[-1] >= x else None
        res[lab] = dict(X1=X1[-1], X2=X2[-1], T_out=T[-1], Tmax=T.max(), zTmax=z[np.argmax(T)], Phi_out=Phi[-1], Phi_max=Phi[i], z_Phimax=z[i],
                        z90=zat(0.9), z99=zat(0.99), X_at={zz: (float(np.interp(zz, z, X1)), float(np.interp(zz, z, X2)), float(np.interp(zz, z, T))) for zz in (1, 2, 3, 4, 5, 10, 20)})
    VPFR = S * 20
    cs = {lab: cstr_all(VPFR, cool) for lab, cool in (('ad', False), ('cool', True))}
    out = dict(VPFR=VPFR, S=S, pfr=res, cstr=cs, As=(36 * np.pi)**(1 / 3) * VPFR**(2 / 3), Apfr=np.pi * D * 20, ncp0=ncp(0, 0))
    out['cstr_ad_X90'] = list(cstr_V_for_X(0.90)); out['cstr_ad_X99'] = list(cstr_V_for_X(0.99)); out['cstr_cool_X90'] = list(cstr_V_for_X(0.90, True))
    print(json.dumps(out, indent=1, default=float))
