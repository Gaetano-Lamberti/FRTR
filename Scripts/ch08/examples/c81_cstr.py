# Case study 8.1 - single CSTR at the design conversion
from hi_data import *
tau = CA0*X/r(X)                              # design equation of the CSTR
print('-rA out = %.3f mol/(m3 h) = %.1f%% of the inlet' % (r(X), 100*r(X)/r(0)))
print('tau = %.1f h, V = %.0f m3' % (tau, v0*tau))
