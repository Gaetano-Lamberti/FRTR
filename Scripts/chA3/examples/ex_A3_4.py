"""Example A3.4 - Space time of a first-order PFR by rectangles and trapezoids: k tau = int_0^0.9 dX/(1 - X).
From Reactions to Reactors, Appendix A3 (Numerical Methods)."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from rc_common import *

for h in (0.1, 0.05, 0.01):
    X = np.arange(0, 0.9 + h / 2, h); f = 1 / (1 - X)
    left, right = h * f[:-1].sum(), h * f[1:].sum()           # Eq. (A3.7)
    print('h = %.2f: left %.3f, right %.3f, trapezoids %.3f (exact %.4f)' % (h, left, right, trapz(f, X), np.log(10)))   # Eq. (A3.8)
