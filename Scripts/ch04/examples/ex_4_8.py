"""Example 4.8 - Enzyme kinetics: the Lineweaver–Burk plot.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_8.m).
"""
import numpy as np
from scipy.optimize import curve_fit
CS = np.array([0.5, 1, 2, 4, 8, 16, 32])               # mmol/L
r  = np.array([.0231, .0388, .0680, .0980, .1373, .1584, .1796])
# Lineweaver-Burk: 1/r = 1/rmax + (KM/rmax) (1/CS)
slope, icpt = np.polyfit(1/CS, 1/r, 1)
rmax, KM = 1/icpt, slope/icpt
print('LB : rmax = %.3f, KM = %.2f' % (rmax, KM))
# non-linear least squares (Levenberg-Marquardt)
mm = lambda C, rmax, KM: rmax*C / (KM + C)
P, cov = curve_fit(mm, CS, r, p0=[rmax, KM])
print('NLR: rmax = %.3f, KM = %.2f' % tuple(P),
      ' 95% hw:', (2.571*np.sqrt(np.diag(cov))).round(3))
