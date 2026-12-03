# Case study 8.1 - plug-flow reactor: area under the Levenspiel curve
from hi_data import *
from scipy.integrate import quad
tau = CA0*quad(lambda x: 1/r(x), 0, X)[0]     # Eq. (5.5)
xs = np.append(np.arange(0, X, 0.01), X)      # spreadsheet grid, last step shorter
tau_tr = CA0*np.trapezoid(1/r(xs), xs)        # trapezoidal rule
print('tau = %.2f h (trapezoids, step 0.01: %.2f h), V = %.1f m3'
      % (tau, tau_tr, v0*tau))
