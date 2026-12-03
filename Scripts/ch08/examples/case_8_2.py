"""Case study 8.2 - Autocatalytic reaction (biomass growth with Monod kinetics, high-Ks limit): CSTR,
washout, PFR with recycle (R = 1 and optimal R). All the numbers of Section 8.2.
From Reactions to Reactors, Chapter 8."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

mumax, Ks, Y, S0 = 0.25, 200.0, 0.5, 50.0        # h-1, g/m3, g/g, g/m3
k = mumax / (Y * Ks)                              # m3 g-1 h-1
CA0 = Y * S0; a = k * CA0                        # g/m3 ; h-1
Xf = 0.95; v0 = 100.0                            # m3/h
inv = lambda X: 1 / (k * CA0**2 * X * (1 - X))   # m3 h g-1
tauC = 1 / (a * (1 - Xf)); VC = v0 * tauC
tau_wash = 1 / a                                  # minimum tau for a non-trivial steady state
def tauR(R):
    X1 = R * Xf / (R + 1)
    return (R + 1) / a * (np.log(Xf / (1 - Xf)) - np.log(X1 / (1 - X1)))
R1 = 1.0; tau1 = tauR(R1); X1a = R1 * Xf / (R1 + 1)
m = minimize_scalar(tauR, bounds=(1e-3, 20), method='bounded'); Ro = m.x; tauo = m.fun; X1o = Ro * Xf / (Ro + 1)
mean = quad(inv, X1o, Xf)[0] / (Xf - X1o)
# CSTR to X = 0.5 followed by a PFR (for comparison)
t1 = 1 / (a * 0.5); t2 = (np.log(Xf / (1 - Xf)) - 0) / a
taus = {R_: tauR(R_) for R_ in (0.05, 0.1, 0.2, 0.3, 0.5, 1, 2, 5)}
err = 1 - Ks / (Ks + S0)                          # error of the high-Ks limit of the Monod law at S0
out = dict(k=k, CA0=CA0, a=a, tauC=tauC, VC=VC, tau_wash=tau_wash, tau1=tau1, V1=v0 * tau1, X1a=X1a, Ro=Ro, tauo=tauo, Vo=v0 * tauo, X1o=X1o,
           inv_in=inv(X1o), mean=mean, tCSTRhalf=t1, tPFR2=t2, tcomb=t1 + t2, Vcomb=v0 * (t1 + t2), taus=taus, monod_err=err, invXf=inv(Xf), invmin=inv(0.5))
if __name__ == '__main__':
    header('Case study 8.2 - autocatalytic reaction')
    for kk, v in out.items():
        print('%-10s %s' % (kk, v))
