"""Example A3.2 - Accuracy of the finite differences: rates from concentrations sampled every 2 min
(first order, k = 0.2 1/min, error-free data).
From Reactions to Reactors, Appendix A3 (Numerical Methods)."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from rc_common import *

k, dt = 0.2, 2.0
t = np.arange(0, 10.1, dt); C = np.exp(-k * t)
print('   t      CA    backward  forward  centered   exact')
for i in range(len(t)):
    bw = -(C[i] - C[i - 1]) / dt if i > 0 else np.nan                    # Eq. (A3.2)
    fw = -(C[i + 1] - C[i]) / dt if i < len(t) - 1 else np.nan
    ce = -(C[i + 1] - C[i - 1]) / (2 * dt) if 0 < i < len(t) - 1 else np.nan   # Eq. (A3.3)
    print('%5.0f  %.4f  %7.4f  %7.4f  %7.4f  %7.4f' % (t[i], C[i], bw, fw, ce, k * C[i]))
print('numpy.gradient gives the same centered differences:', (-np.gradient(C, t)[1:-1]).round(4))
