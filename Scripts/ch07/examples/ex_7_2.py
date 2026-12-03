"""Example 7.2 - Optimal temperature for a reversible exothermic reaction.
From Reactions to Reactors, Chapter 7. Python version of the listing (a MATLAB twin is in ex_7_2.m).
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar, minimize
R, Tmax, Xf = 8.314, 370.0, 0.80
kf = lambda T: 0.050*np.exp(-50e3/R*(1/T - 1/300))   # 1/min
K  = lambda T: 100*np.exp(60e3/R*(1/T - 1/300))      # van 't Hoff
r  = lambda X, T: kf(T)*(1 - X) - kf(T)/K(T)*X       # r/CA0
Xe = lambda T: K(T)/(1 + K(T))
print('XAe: 300 K %.2f, 350 K %.2f, 370 K %.2f'
      % (Xe(300), Xe(350), Xe(370)))
# (a) best isothermal PFR: tau = -ln(1 - X/Xe)/(kf + kb)
tiso = lambda T: -np.log(1 - Xf/Xe(T))/(kf(T)*(1 + 1/K(T)))
o = minimize_scalar(tiso, bounds=(300, 346), method='bounded')
print('(a) isothermal: T = %.0f K, tau = %.2f min' % (o.x, o.fun))
# (b) optimal progression: max rate at each X, T <= Tmax
Topt = lambda X: minimize_scalar(lambda T: -r(X, T), bounds=(280, Tmax),
                                 method='bounded').x
print('    Topt(0.5) = %.0f K, Topt(0.8) = %.0f K' % (Topt(.5), Topt(.8)))
print('(b) optimal: tau = %.2f min'
      % quad(lambda X: 1/r(X, Topt(X)), 0, Xf, limit=200)[0])
# (c) adiabatic stages, dTad = 60 K: p = [T_in..., X_out...]
def tau_stages(p, N):
    Tin, Xs = p[:N], np.r_[0, p[N:], Xf]
    tot = 0.0
    for j in range(N):
        a, b = Xs[j], Xs[j + 1]
        Tj = lambda X: Tin[j] + 60*(X - a)
        if b <= a or Tj(b) > Tmax or r(b, Tj(b)) <= 0:
            return 1e3                 # infeasible
        tot += quad(lambda X: 1/r(X, Tj(X)), a, b)[0]
    return tot
for N, p0 in [(2, [333, 326, 0.54]), (3, [343, 339, 332, 0.44, 0.67])]:
    o = minimize(tau_stages, p0, args=(N,), method='Nelder-Mead',
                 options=dict(xatol=1e-4, fatol=1e-6, maxiter=4000))
    print('(c) %d stages: tau = %.2f min, T_in =' % (N, o.fun),
          np.round(o.x[:N]), 'X =', np.round(o.x[N:], 2))
