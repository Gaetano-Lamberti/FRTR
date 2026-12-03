"""Case study 8.7 - Series-parallel reactions A + B -> C, 2 C -> B + D (the written test of Example 6.4) in a
tubular reactor at 40 bar: rate constants from the batch data at 300 and 330 K (Table 8.10), isothermal, cooled
and adiabatic PFR, explicit Euler, maximum yield of C versus temperature. All the numbers of Section 8.7.
From Reactions to Reactors, Chapter 8."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy.integrate import solve_ivp
from _base87 import *

out = dict(fit=fit, k300=k(300), k330=k(330), Ctot0=P / (R * T0), CA0=0.25 * P / (R * T0), ncp0=F0 @ cp,
           dTad1=-dH[0] * F0[0] / (F0 @ cp), Uav=U * 4 / Din, Ac=Ac)
prof = {}
for m in ('iso', 'cool', 'ad'):
    z, y = pfr(m, 30, 30001); F = y[:5]; T = y[5]; C = F / F.sum(0) * P / (R * T) / 1000
    j = np.argmax(C[2]); i = np.argmax(F[2])
    rows = {}
    for zz in (0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 5, 10, 20, 30):
        q = int(round(zz / (z[1] - z[0]))); rows[zz] = dict(F=(F[:, q] * 1e3).tolist(), T=T[q], C=C[:, q].tolist(), XA=1 - F[0, q] / F0[0])
    out[m] = dict(zCmax=z[j], Cmax=C[2, j], T_Cmax=T[j], XA_Cmax=1 - F[0, j] / F0[0], F_Cmax=F[:, j] * 1e3, C_at_Cmax=C[:, j],
                  zFmax=z[i], YCmax=F[2, i] / F0[0], XA_Fmax=1 - F[0, i] / F0[0], T_Fmax=T[i], Tmax=T.max(), zTmax=z[np.argmax(T)],
                  rows=rows, Tout=T[-1], YC30=F[2, -1] / F0[0], YD30=F[3, -1] / F0[0], V_Cmax=Ac * z[j])
    prof[m] = dict(z=z, F=F, T=T, C=C)
# Euler study (cooled and adiabatic)
eu = {}
for m in ('cool', 'ad'):
    for dz in (0.5, 0.25, 0.1, 0.05):
        e = euler(m, dz, 5); Fe = e[:, 1:6].T; Te = e[:, 6]; Ce = Fe / Fe.sum(0) * P / (R * Te) / 1000; j = np.argmax(Ce[2])
        eu[f'{m}_{dz}'] = dict(z=e[j, 0], Cmax=Ce[2, j], T=Te[j])
out['euler'] = eu
# batch model at 300 K: maximum yield of C (same trajectory in X)
f = lambda t, c: [-0.4832 * c[0] * c[1], -0.4832 * c[0] * c[1] + 0.9589 * c[2]**2, 0.4832 * c[0] * c[1] - 2 * 0.9589 * c[2]**2]
tb = np.linspace(0, 10, 10001); sb = solve_ivp(f, (0, 10), [1, 1, 0], t_eval=tb, rtol=1e-11, atol=1e-13); jb = np.argmax(sb.y[2])
out['batch300'] = dict(t=tb[jb], CCmax=sb.y[2, jb], XA=1 - sb.y[0, jb])
# isothermal maximum yield versus T
TT = np.arange(270, 421, 5.0); Ym = []; Xm = []
for Ti in TT:
    def rr(z, y):
        r, Cc = rates(y, Ti); return Ac * NU.T @ r
    s = solve_ivp(rr, (0, 200), F0, rtol=1e-10, atol=1e-13, dense_output=True, method='LSODA')
    zz = np.linspace(0, 200, 40001); Fz = s.sol(zz); i = np.argmax(Fz[2]); Ym.append(Fz[2, i] / F0[0]); Xm.append(1 - Fz[0, i] / F0[0])
out['Ymax_T'] = dict(T=TT.tolist(), Y=Ym, X=Xm)
if __name__ == '__main__':
    header('Case study 8.7 - series-parallel reactions in a tubular reactor')
    print('fit', fit)
    for m in ('iso', 'cool', 'ad'):
        print(m, {kk: out[m][kk] for kk in ('zCmax', 'Cmax', 'T_Cmax', 'XA_Cmax', 'zFmax', 'YCmax', 'XA_Fmax', 'Tmax', 'zTmax', 'Tout', 'YC30', 'V_Cmax')})
    print('batch300', out['batch300']); print('euler', out['euler'])
    print('Ymax(T)', list(zip(TT, np.round(Ym, 4), np.round(Xm, 3))))
    print('dTad1', out['dTad1'], 'ncp0', out['ncp0'], 'Uav', out['Uav'])
