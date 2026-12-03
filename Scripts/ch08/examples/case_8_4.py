"""Case study 8.4 - Ethylbenzene dehydrogenation: EB = ST + H2 (1, reversible), EB -> BZ + C2H4 (2).
Pseudo-homogeneous kinetics on the bed volume (Sheel & Crowe 1969); thermodynamics from Appendix A1
(_thermo84.py): cp(T), dH_j(T), K_j(T). Adiabatic and heated PFR and CSTR of 250 L, explicit Euler as in the
spreadsheet, isothermal reference. All the numbers of Section 8.4.
From Reactions to Reactors, Chapter 8."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, brentq
from _thermo84 import SP, NU, cp, H, dH, K, p0

k10, E1, k20, E2 = 1.47e5, 90.98e3, 9.02e10, 207.99e3     # 1/s, J/mol
P = 1.0e5                                                  # Pa
nEB0, nW = 1000 / 3600, 9000 / 3600                        # mol/s
n0 = np.array([nEB0, 0, 0, 0, 0, nW])
T0 = 900.0; V = 0.25                                       # K, m3
Ta = 925.0                                                 # K, heating medium (molten salt)
UA = 1000.0                                                # W/K  (PFR: U a_v = UA/V)
uav = UA / V

def flows(x1, x2): return n0 + NU[0] * x1 + NU[1] * x2
def k(T): return k10 * np.exp(-E1 / (R * T)), k20 * np.exp(-E2 / (R * T))
def rates(T, x1, x2):
    n = flows(x1, x2); C = n / n.sum() * P / (R * T)
    k1, k2 = k(T); KC = K(0, T) * p0 / (R * T)
    return k1 * (C[0] - C[1] * C[2] / KC), k2 * C[0]
def ncp(x1, x2, T): return sum(ni * cp(s, T) for ni, s in zip(flows(x1, x2), SP))
def Hflow(x1, x2, T): return sum(ni * H(s, T) for ni, s in zip(flows(x1, x2), SP))
H0 = Hflow(0, 0, T0)

def Xeq(T):  # equilibrium conversion of reaction 1 alone at T (no reaction 2)
    KC = K(0, T) * p0 / (R * T)
    f = lambda x: (x * x) / ((1 - x) * (nEB0 + nW + nEB0 * x) / nEB0) * P / (R * T) - KC
    return brentq(f, 1e-9, 1 - 1e-9)

def pfr(heated, Vend=V, npts=501):
    def f(v, y):
        x1, x2, T = y; r1, r2 = rates(T, x1, x2)
        q = uav * (Ta - T) if heated else 0.0
        return [r1, r2, (-dH(0, T) * r1 - dH(1, T) * r2 + q) / ncp(x1, x2, T)]
    vv = np.linspace(0, Vend, npts)
    s = solve_ivp(f, (0, Vend), [0, 0, T0], t_eval=vv, method='LSODA', rtol=1e-10, atol=1e-12)
    return vv, *s.y

def pfr_euler(heated, N):  # what the spreadsheet does
    h = V / N; x1 = x2 = 0.0; T = T0
    for _ in range(N):
        r1, r2 = rates(T, x1, x2); q = uav * (Ta - T) if heated else 0.0
        dT = (-dH(0, T) * r1 - dH(1, T) * r2 + q) / ncp(x1, x2, T)
        x1, x2, T = x1 + h * r1, x2 + h * r2, T + h * dT
    return x1 / nEB0, x2 / nEB0, T

def cstr_res(y, heated, Vr=V):
    x1, x2, T = y; r1, r2 = rates(T, x1, x2)
    Q = uav * Vr * (Ta - T) if heated else 0.0
    return [(x1 - r1 * Vr) / nEB0, (x2 - r2 * Vr) / nEB0, (Hflow(x1, x2, T) - H0 - Q) / 1e4]
def cstr_all(heated, Vr=V):
    sols = []
    for Tg in np.linspace(700, 1000, 31):
        for Xg in (0.05, 0.3, 0.6):
            y, info, ier, msg = fsolve(cstr_res, [Xg * nEB0 * 0.9, Xg * nEB0 * 0.1, Tg], args=(heated, Vr), full_output=True, xtol=1e-13)
            if ier == 1 and max(abs(np.array(cstr_res(y, heated, Vr)))) < 1e-9 and y[0] >= -1e-12 and y[1] >= 0 and y[0] + y[1] < nEB0:
                if not any(abs(y[2] - s[2]) < 0.01 for s in sols): sols.append(list(y))
    return sorted(sols, key=lambda s: s[2])

def summary(x1, x2, T):
    X1, X2 = x1 / nEB0, x2 / nEB0
    n = flows(x1, x2); C = n / n.sum() * P / (R * T); KC = K(0, T) * p0 / (R * T)
    Qr = C[1] * C[2] / C[0] / KC       # reaction quotient / K: approach to equilibrium
    return dict(X=X1 + X2, X1=X1, X2=X2, Phi=X1 / (X1 + X2), T=T, approach=Qr, Xeq=Xeq(T), yST=n[1] / n.sum(), Qdot=None)

def results():
    out = dict(V=V, T0=T0, Ta=Ta, UA=UA, nEB0=nEB0, nW=nW, Q0=(nEB0 + nW) * R * T0 / P,
               tau0=V / ((nEB0 + nW) * R * T0 / P), ncp0=ncp(0, 0, T0),
               k900=k(900), K1={T: K(0, T) for T in (800, 850, 900, 950, 1000)},
               dH={T: (dH(0, T), dH(1, T)) for T in (298.15, 800, 850, 900, 950, 1000)},
               Xeq={T: Xeq(T) for T in (800, 850, 900, 950, 1000)})
    for lab, ht in (('ad', False), ('heat', True)):
        vv, x1, x2, T = pfr(ht)
        s = summary(x1[-1], x2[-1], T[-1])
        s['Tmin'] = T.min(); s['Tmax'] = T.max()
        s['Qdot'] = UA / V * trapz(Ta - T, vv) if ht else 0.0
        out['pfr_' + lab] = s
        sols = cstr_all(ht)
        out['cstr_' + lab + '_n'] = len(sols)
        s = summary(*sols[0]); s['Qdot'] = UA * (Ta - sols[0][2]) if ht else 0.0
        out['cstr_' + lab] = s
        out['euler_' + lab] = {N: pfr_euler(ht, N) for N in (5, 10, 25, 100)}
    def iso(Tf):   # isothermal reference
        s = solve_ivp(lambda v, y: list(rates(Tf, *y)), (0, V), [0, 0], rtol=1e-10, atol=1e-12)
        return summary(s.y[0, -1], s.y[1, -1], Tf)
    out['pfr_iso900'] = iso(900.0)
    return out

if __name__ == '__main__':
    header('Case study 8.4 - ethylbenzene dehydrogenation')
    for kk, vv in results().items():
        print(kk, vv)
    for lab, ht in (('ad', False), ('heat', True)):   # longer PFRs, to see where each would go
        vv, x1, x2, T = pfr(ht, Vend=2.0, npts=801); X = (x1 + x2) / nEB0
        print(lab, 'V for X = 0.5:', np.interp(0.5, X, vv) if X[-1] > 0.5 else None, ' X(2 m3) =', X[-1], ' Phi =', x1[-1] / nEB0 / X[-1], ' T =', T[-1])
