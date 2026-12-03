"""Example A3.5 - Activation energy from an Arrhenius plot by linear regression (rate constants of Example 4.21).
From Reactions to Reactors, Appendix A3 (Numerical Methods)."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from rc_common import *
from scipy import stats

T = np.array([310, 320, 330, 340, 350.]); k = np.array([0.00765, 0.01862, 0.05205, 0.11849, 0.28933])
x, y = 1 / T, np.log(k)
Sxx = ((x - x.mean())**2).sum(); Sxy = ((x - x.mean()) * (y - y.mean())).sum()
b = Sxy / Sxx; a = y.mean() - b * x.mean()                                   # Eq. (A3.10)
SSE = ((y - a - b * x)**2).sum(); R2 = 1 - SSE / ((y - y.mean())**2).sum()
sb = np.sqrt(SSE / (len(x) - 2) / Sxx); tq = stats.t.ppf(0.975, len(x) - 2)
print('mean 1/T = %.4e, mean ln k = %.4f, Sxx = %.4e, Sxy = %.4e' % (x.mean(), y.mean(), Sxx, Sxy))
print('b = %.0f K, a = %.2f, R2 = %.4f' % (b, a, R2))
print('Ea = %.1f +- %.1f kJ/mol (95%%), k0 = %.2e 1/min' % (-b * R / 1e3, tq * sb * R / 1e3, np.exp(a)))
for Ti, yi in zip(T, y): print('  T = %.0f  ln k = %.3f  fitted %.3f' % (Ti, yi, a + b / Ti))
