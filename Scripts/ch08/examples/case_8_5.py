"""Case study 8.5 - SO2 oxidation, SO2 + 1/2 O2 = SO3, as a pseudo-first-order reversible exothermic reaction.
Thermodynamics from Appendix A1 (_thermo85.py); illustrative kinetics r = k (C_SO2 - C_SO3/K'), K' = K (y_O2 p/p0)^0.5
(_base85.py). Optimal temperature, adiabatic PFR and CSTR, three adiabatic beds with interstage cooling,
ideal optimal progression, jacketed PFR, Euler and trapezoidal checks. All the numbers of Section 8.5.
The optimizations take about a minute.
From Reactions to Reactors, Chapter 8."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy.integrate import solve_ivp
from scipy.optimize import minimize, minimize_scalar, brentq
from _base85 import *

Tmax, Tmin = 890.0, 680.0; XT = 0.95; X7 = 0.70
out = dict(a=a, nT0=nT0, Q700=nT0 * R * 700 / P, ncp0=ncp(0, 700), k890=k(890),
           dH={T: dH(T) for T in (298.15, 700, 800, 900)}, K={T: K(T) for T in (700, 750, 800, 850, 900)},
           Xe={T: xi_eq(T) / a for T in (650, 700, 750, 800, 850, 900)},
           dTad=T_ad(a, 700) - 700, C0_700=0.08 * P / (R * 700))
# ---- optimal temperature curve and equilibrium temperature
def Topt(x): return minimize_scalar(lambda T: -rate(x, T), bounds=(600, 1100), method='bounded', options=dict(xatol=1e-4)).x
def Teq(x): return brentq(lambda T: xi_eq(T) - x, 450, 1400)
out['Topt'] = {X: Topt(X * a) for X in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95)}
out['Teq'] = {X: Teq(X * a) for X in (0.1, 0.3, 0.5, 0.7, 0.9, 0.95)}
out['X_Tmax'] = brentq(lambda X: Topt(X * a) - Tmax, 0.3, 0.8)
# ---- adiabatic beds (integration on xi)
def bed(Tin, xi, xo, dense=False):
    def f(x, y):
        T = y[1]; r = rate(x, T)
        return [1 / r if r > 1e-9 else 1e6, -dH(T) / ncp(x, T)]
    s = solve_ivp(f, (xi, xo), [0, Tin], rtol=1e-8, atol=1e-7, dense_output=dense)
    return (s if dense else (s.y[0, -1], s.y[1, -1]))
def ad_intersection(Tin): return brentq(lambda x: x - xi_eq(T_ad(x, Tin)), 1e-3, a - 1e-6)
out['ad_eq_700'] = (ad_intersection(700) / a, T_ad(ad_intersection(700), 700))
out['ad_eq_680'] = (ad_intersection(680) / a, T_ad(ad_intersection(680), 680))
out['Tin_max_95'] = brentq(lambda T: T_ad(XT * a, T) - Teq(XT * a), 300, 700)
# adiabatic PFR, X = 0.70: best inlet temperature
b = minimize_scalar(lambda T: bed(T, 0, X7 * a)[0], bounds=(Tmin, 760), method='bounded')
out['pfr_ad'] = dict(Tin=b.x, V=bed(b.x, 0, X7 * a)[0], Tout=bed(b.x, 0, X7 * a)[1], V700=bed(700, 0, X7 * a)[0], Tout700=bed(700, 0, X7 * a)[1])
# adiabatic CSTR
def Vcstr(Tin, X):
    x = X * a; T = T_ad(x, Tin); r = rate(x, T); return (x / r if r > 0 else 1e12), T
for lab, X, lo, hi in (('cstr_ad', X7, 550, 760), ('cstr_ad95', XT, 350, 560)):
    bc = minimize_scalar(lambda T: Vcstr(T, X)[0], bounds=(lo, hi), method='bounded', options=dict(xatol=1e-4))
    V, T = Vcstr(bc.x, X); out[lab] = dict(Tin=bc.x, V=V, T=T, Topt=Topt(X * a))
# steady states of the CSTRs: G(T) = xi(T) from the mass balance; R(T) = xi on the adiabatic line
def cstr_states(Tin, V):
    def xi_mb(T):  # mass balance xi = r V, solved for xi at given T
        return brentq(lambda x: x - V * rate(x, T), 0, xi_eq(T))
    TT = np.linspace(Tin + 0.01, Tin + 300, 3000)
    g = np.array([xi_mb(T) for T in TT]); hline = np.array([brentq(lambda x: T_ad(x, Tin) - T, 0, a) if T_ad(a, Tin) > T else a for T in TT])
    d = g - hline; idx = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
    sts = [(float(TT[i] - d[i] * (TT[i + 1] - TT[i]) / (d[i + 1] - d[i]))) for i in idx]
    return TT, g, hline, [(T, xi_mb(T) / a) for T in sts]
for lab in ('cstr_ad', 'cstr_ad95'):
    out[lab]['states'] = cstr_states(out[lab]['Tin'], out[lab]['V'])[3]
# ---- three beds with interstage cooling, X = 0.95
def Vstages(p, ret=False):
    T1, T2, T3, f1, f2 = p; x1, x2 = f1 * a, f2 * a
    if not (0 < x1 < x2 < XT * a) or min(T1, T2, T3) < Tmin: return 1e9
    v = 0; res = []
    for Tin, xi, xo in ((T1, 0, x1), (T2, x1, x2), (T3, x2, XT * a)):
        if xo >= xi_eq(Tin) * 0.999: return 1e9
        vi, To = bed(Tin, xi, xo)
        if not np.isfinite(vi) or vi > 1e5: return 1e9
        v += vi + 1e2 * max(0, To - Tmax)**2
        res.append(dict(Tin=Tin, Xin=xi / a, Xout=xo / a, Tout=To, V=vi, rin=rate(xi, Tin), rout=rate(xo, To)))
    return res if ret else v
best = None
for g in ([700, 720, 700, 0.6, 0.85], [737, 759, 732, 0.65, 0.87], [690, 740, 720, 0.7, 0.9]):
    r3 = minimize(Vstages, g, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-5, fatol=1e-7))
    if best is None or r3.fun < best.fun: best = r3
out['beds3'] = Vstages(best.x, True); out['beds3_V'] = sum(s['V'] for s in out['beds3'])
out['beds3_Q'] = [ncp(s['Xout'] * a, 0.5 * (s['Tout'] + n['Tin'])) * (s['Tout'] - n['Tin']) for s, n in zip(out['beds3'][:-1], out['beds3'][1:])]
# ---- ideal optimal progression
def Tpath(x): return min(Tmax, max(Tmin, Topt(x)))
xs = np.linspace(0, XT * a, 600); Ts = np.array([Tpath(x) for x in xs]); rs = np.array([rate(x, T) for x, T in zip(xs, Ts)])
opt = dict(xi=xs, T=Ts, r=rs)
out['opt_V95'] = trapz(1 / rs, xs)
m7 = xs <= X7 * a + 1e-9; out['opt_V70'] = trapz(1 / rs[m7], xs[m7])
# ---- jacketed PFR
def jpfr(T0, Tc, Ua, Vend=400, X=XT):
    def f(V, y):
        x, T = y; r = rate(x, T)
        return [r, (-dH(T) * r + Ua * (Tc - T)) / ncp(x, T)]
    ev = lambda V, y: y[0] - X * a; ev.terminal = True
    return solve_ivp(f, (0, Vend), [0, T0], events=ev, rtol=1e-9, atol=1e-7, max_step=0.25)
def obj(p):
    T0, Tc, Ua = p
    if T0 < Tmin or Ua < 0: return 1e9
    s = jpfr(T0, Tc, Ua)
    if s.status != 1: return 1e4 + 1e3 * (XT * a - s.y[0, -1])
    return s.t[-1] + 10 * max(0, s.y[1].max() - Tmax)**2
rj = minimize(obj, [829.6, 741.7, 5117.5], method='Nelder-Mead', options=dict(maxiter=3000, xatol=1e-4, fatol=1e-7))
T0j, Tcj, Uaj = rj.x; s = jpfr(*rj.x)
out['jacket'] = dict(T0=T0j, Tc=Tcj, Ua=Uaj, V=s.t[-1], Tmaxpath=s.y[1].max(), Tout=s.y[1, -1],
                     Q=trapz(Uaj * (s.y[1] - Tcj), s.t), V70=float(np.interp(X7 * a, s.y[0], s.t)))
jacket = dict(V=s.t, xi=s.y[0], T=s.y[1])
r2 = minimize(lambda p: obj([700.0, p[0], p[1]]), [742.8, 3353], method='Nelder-Mead', options=dict(maxiter=2000, xatol=1e-4, fatol=1e-7))
s2 = jpfr(700, *r2.x); out['jacket700'] = dict(Tc=r2.x[0], Ua=r2.x[1], V=s2.t[-1], Tmaxpath=s2.y[1].max())
# Euler check on bed 1 (spreadsheet): steps in xi
def euler_bed(Tin, xi, xo, N):
    h = (xo - xi) / N; x = xi; T = Tin; V = 0
    for _ in range(N):
        r = rate(x, T); V += h / r; T += h * (-dH(T)) / ncp(x, T); x += h
    return V, T
b1 = out['beds3'][0]; out['euler_bed1'] = {N: euler_bed(b1['Tin'], 0, b1['Xout'] * a, N) for N in (10, 20, 50, 200)}
def trap_bed(Tin, xi, xo, N):  # trapezoidal rule on 1/r, T from the enthalpy balance at the nodes
    xs = np.linspace(xi, xo, N + 1); T = [T_ad(x, Tin, xi) for x in xs]
    return trapz([1 / rate(x, t) for x, t in zip(xs, T)], xs)
out['trap_bed1'] = {N: trap_bed(b1['Tin'], 0, b1['Xout'] * a, N) for N in (10, 20, 50)}
if __name__ == '__main__':
    header('Case study 8.5 - SO2 oxidation')
    for kk, vv in out.items():
        print(kk, vv)
