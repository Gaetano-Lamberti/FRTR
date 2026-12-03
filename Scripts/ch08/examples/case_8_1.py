"""Case study 8.1 - H2 + I2 = 2 HI at 673.15 K and 1 bar: batch reactor (7 h + 1 h), single CSTR, two CSTRs
in series (equal volumes and minimum total volume), PFR. All the numbers of Section 8.1 and Table 8.1.
From Reactions to Reactors, Chapter 8. The step-by-step listings of the section are c81_*.py (Python) and
c81_*.m (MATLAB) in this folder; the Excel version is ../excel/case_8_1.xlsx."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy.integrate import quad, IntegrationWarning
import warnings; warnings.simplefilter('ignore', IntegrationWarning)   # brentq probes points very close to Xe
from scipy.optimize import brentq, minimize_scalar

T, p = 673.15, 1e5
k0f, Ef, dH = 1e11 * 1e-3, 165e3, -9.48e3          # m3 mol-1 s-1, J/mol, J/mol
kf = k0f * np.exp(-Ef / (R * T)) * 3600            # m3 mol-1 h-1
K = 54.0 * np.exp(-dH / R * (1 / T - 1 / 700.0)); kb = kf / K
Ctot = p / (R * T); CA0 = Ctot / 2
a = kf * CA0                                        # h-1
Xe = np.sqrt(K) / (2 + np.sqrt(K))
f = lambda X: (1 - X)**2 - 4 * X**2 / K            # r = kf CA0^2 f(X)
r = lambda X: kf * CA0**2 * f(X)                    # mol m-3 h-1
tr, td = 7.0, 1.0
X = brentq(lambda x: quad(lambda y: 1 / f(y), 0, x, limit=200)[0] - a * tr, 0, Xe - 1e-12)
# analytic check, Eq. (8.4)
alpha = kf - 4 * kb; roots = np.sort(np.roots([alpha, -2 * kf * CA0, kf * CA0**2])); y1, y2 = roots; y = CA0 * X
t_an = 1 / (alpha * (y2 - y1)) * np.log(y1 * (y2 - y) / (y2 * (y1 - y)))
MHI = 0.12791; P_kg = 200.0; P = P_kg / MHI          # mol HI/day
nb = 24 / (tr + td)
VB = P / nb / (2 * CA0 * X)
nHI = P / 24; nA0 = nHI / (2 * X); v0 = nA0 / CA0     # mol/h, m3/h
tauC = CA0 * X / r(X); VC = v0 * tauC
# two equal CSTRs
g = lambda x1: x1 / r(x1) - (X - x1) / r(X)
X1e = brentq(g, 1e-6, X - 1e-6); tau1 = CA0 * X1e / r(X1e); V2eq = 2 * v0 * tau1
# minimum total volume
tot = lambda x1: CA0 * (x1 / r(x1) + (X - x1) / r(X))
m = minimize_scalar(tot, bounds=(1e-4, X - 1e-4), method='bounded'); X1m = m.x
V1m = v0 * CA0 * X1m / r(X1m); V2m = v0 * CA0 * (X - X1m) / r(X); Vmin = V1m + V2m
# optimality condition: slope of 1/r at X1 = (1/r(X) - 1/r(X1))/X1
h = 1e-6; slope = (1 / r(X1m + h) - 1 / r(X1m - h)) / (2 * h); diag = (1 / r(X) - 1 / r(X1m)) / X1m
tauP = quad(lambda x: 1 / f(x), 0, X, limit=200)[0] / a; VP = v0 * tauP
# trapezoidal rule with step 0.01 (as in the spreadsheet)
xs = np.linspace(0, X, 74); trap = trapz(1 / f(xs), xs) / a
out = dict(kf_m3molh=kf, kf_Lmols=kf / 3600 * 1e3, K=K, kb=kb, Ctot=Ctot, CA0=CA0, a=a, Xe=Xe, X=X, XoverXe=X / Xe, t_an=t_an,
           P_mol=P, nb=nb, nHI_batch=P / nb, VB=VB, nHI=nHI, nA0=nA0, v0=v0, tauC=tauC, VC=VC, X1e=X1e, tau1=tau1, V2eq=V2eq, Veach=V2eq / 2,
           X1m=X1m, V1m=V1m, V2m=V2m, Vmin=Vmin, slope=slope, diag=diag, tauP=tauP, VP=VP, trap=trap, rX=r(X), r0=r(0))
if __name__ == '__main__':
    header('Case study 8.1 - H2 + I2 = 2 HI')
    for k_, v in out.items():
        print('%-12s %s' % (k_, v))
