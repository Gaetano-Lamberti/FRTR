"""Example A3.3 - Euler's method for a second-order batch reaction, dCA/dt = -k CA^2, k = 0.5 L/(mol min), CA0 = 1 mol/L.
From Reactions to Reactors, Appendix A3 (Numerical Methods)."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from rc_common import *

k, CA0, tend = 0.5, 1.0, 4.0
for h in (1.0, 0.5, 0.1):
    t = np.arange(0, tend + h / 2, h)
    C = euler(lambda t, C: -k * C**2, CA0, t)          # Eq. (A3.5)
    print('h = %.1f min: CA(4 min) = %.4f, exact %.4f, error %+.4f' % (h, C[-1], CA0 / (1 + k * CA0 * tend), C[-1] - CA0 / (1 + k * CA0 * tend)))
t = np.arange(0, 4.01, 0.5); C = euler(lambda t, C: -k * C**2, CA0, t)
for a, b in zip(t, C): print('  t = %.1f  CA = %.4f  exact %.4f' % (a, b, CA0 / (1 + k * CA0 * a)))
