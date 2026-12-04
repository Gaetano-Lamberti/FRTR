"""Problem 6.11.

Benzene (B) is pyrolyzed at 1034 °R (574 K) and 1 atm in a PFR fed with 10 000 lbmol/h of pure benzene.
Diphenyl (D) is formed by 2 C6H6 <=> C12H10 + H2 (1), and reacts further with benzene to triphenyl (T) by
C6H6 + C12H10 <=> C18H14 + H2 (2). The rates of disappearance of benzene are
(-rB)1 = f1 (pB^2 - pD pH/K1) and (-rB)2 = f2 (pD pB - pT pH/K2), with fj = fj0 exp(-15200/T) (T in °R),
f10 = 14.96e6 and f20 = 8.67e6 lbmol/(h ft3 atm2), K1 = 0.312 and K2 = 0.480.
(a) Using the partial conversions of benzene XB1 and XB2, show that eps_B1 = eps_B2 = 0, express the partial
pressures, and write the design equations. (b) Compute the partial conversions and the outlet composition for
V = 1000 ft3 and V = 10 000 ft3, and compare them with equilibrium. (c) Find the volume that converts 50% of the
benzene, and the volume that gives the maximum amount of diphenyl.

From Reactions to Reactors, Chapter 6; the solution is in Appendix A4.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, fsolve, minimize_scalar

T, P, K1, K2, FB0 = 1034.0, 1.0, 0.312, 0.480, 10000.0      # °R, atm, -, -, lbmol/h
f1 = 14.96e6 * np.exp(-15200 / T); f2 = 8.67e6 * np.exp(-15200 / T)   # lbmol/(h ft3 atm2)


def rates(X):                       # (-rB)1, (-rB)2 in lbmol/(h ft3); eps = 0: total flow = FB0
    x1, x2 = X
    pB, pD, pT, pH = P * (1 - x1 - x2), P * (x1 / 2 - x2), P * x2, P * (x1 / 2 + x2)
    return np.array([f1 * (pB**2 - pD * pH / K1), f2 * (pD * pB - pT * pH / K2)])


def y(X):                           # mole fractions B, D, T, H
    x1, x2 = X
    return np.array([1 - x1 - x2, x1 / 2 - x2, x2, x1 / 2 + x2])


sol = solve_ivp(lambda V, X: rates(X) / FB0, [0, 20000], [0, 0], dense_output=True, rtol=1e-10, atol=1e-12)   # Eq. (6.6)
print('P11: f1 = %.3f, f2 = %.3f lbmol/(h ft3 atm2)' % (f1, f2))
for V in (1000, 10000):
    X = sol.sol(V)
    print('  V = %5d ft3: XB1 = %.3f, XB2 = %.3f, XB = %.3f; y (B, D, T, H) = %s' % (V, *X, X.sum(), np.round(y(X), 3)))
Xe = fsolve(lambda X: rates(X) / [f1, f2], [0.5, 0.1])
print('  equilibrium:  XB1 = %.3f, XB2 = %.3f, XB = %.3f; y = %s' % (*Xe, Xe.sum(), np.round(y(Xe), 3)))
V50 = brentq(lambda V: sol.sol(V).sum() - 0.5, 100, 10000)
print('  XB = 0.5 at V = %.0f ft3 (XB1 = %.3f, XB2 = %.3f)' % (V50, *sol.sol(V50)))
o = minimize_scalar(lambda V: -y(sol.sol(V))[1], bounds=(500, 8000), method='bounded')
print('  maximum of diphenyl: yD = %.3f at V = %.0f ft3 (XB1 = %.3f, XB2 = %.3f)' % (y(sol.sol(o.x))[1], o.x, *sol.sol(o.x)))
X = np.zeros(2)                     # Euler with dV = 50 ft3, as in a hand calculation
for i in range(15): X = X + rates(X) * 50 / FB0
print('  Euler, dV = 50 ft3: XB1(750 ft3) = %.3f (exact %.3f)' % (X[0], sol.sol(750)[0]))
