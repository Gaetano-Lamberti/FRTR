# Case study 8.1 - H2 + I2 = 2 HI at 673.15 K and 1 bar: data, rate law, feed
import numpy as np
from scipy.optimize import brentq
R, T, p = 8.314, 673.15, 1e5                  # J/(mol K), K, Pa
k0f, Ef = 1e8, 165e3                          # m3/(mol s) (= 1e11 L/(mol s)), J/mol
kf = k0f*np.exp(-Ef/(R*T))*3600               # m3/(mol h)
K = 54.0*np.exp(9.48e3/R*(1/T - 1/700))       # van 't Hoff from KC = 54 at 700 K
kb = kf/K                                     # m3/(mol h)
CA0 = p/(R*T)/2                               # mol/m3, equimolar H2 + I2
Xe = np.sqrt(K)/(2 + np.sqrt(K))              # equilibrium conversion
r = lambda X: kf*CA0**2*((1 - X)**2 - 4*X**2/K)   # -rA, mol/(m3 h), Eq. (8.2)
alpha = kf - 4*kb                             # Eq. (8.4): batch time
y1, y2 = np.sort(np.roots([alpha, -2*kf*CA0, kf*CA0**2]))
t_batch = lambda X: np.log(y1*(y2 - CA0*X)/(y2*(y1 - CA0*X)))/(alpha*(y2 - y1))
tr, td = 7.0, 1.0                             # h, reaction and dead time
X = brentq(lambda x: t_batch(x) - tr, 0, Xe - 1e-9)   # design conversion
nHI = 200/0.12791/24                          # mol/h of HI (200 kg/day)
nA0 = nHI/(2*X); v0 = nA0/CA0                 # feed: mol/h of H2, m3/h
if __name__ == '__main__':
    print('kf = %.4f m3/(mol h), KC = %.1f, kb = %.3e m3/(mol h)' % (kf, K, kb))
    print('CA0 = %.3f mol/m3, Xe = %.3f, -rA(0) = %.2f mol/(m3 h)' % (CA0, Xe, r(0)))
    print('design X = %.3f, nA0 = %.1f mol/h, v0 = %.2f m3/h' % (X, nA0, v0))
