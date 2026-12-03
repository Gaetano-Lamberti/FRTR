"""Example 4.4 - Rates from a fitted curve.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_4.m).
"""
import numpy as np
from scipy.optimize import curve_fit
t  = np.array([0, .5, 1, 1.5, 2, 3, 4, 6, 8, 10])
CA = np.array([1, .806, .663, .571, .493, .381, .287, .173, .107, .065])
# (a) polynomial of degree 4
P = np.polyfit(t, CA, 4)
rP = -np.polyval(np.polyder(P), t)
# (b) CA = CA0 [a exp(-b t) + (1-a) exp(-c t)]
f = lambda t, a, b, c: a*np.exp(-b*t) + (1-a)*np.exp(-c*t)
(a, b, c), _ = curve_fit(f, t, CA, p0=[0.3, 1, 0.2])
rE = a*b*np.exp(-b*t) + (1-a)*c*np.exp(-c*t)
print('a, b, c =', round(a, 3), round(b, 2), round(c, 3))
print('max dev poly, exp:', abs(np.polyval(P, t)-CA).max().round(3),
      abs(f(t, a, b, c)-CA).max().round(3))
print('-rA poly:', rP.round(3))
print('-rA exp :', rE.round(3))
