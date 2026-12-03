"""Example 5.5 - Arrangement of a PFR and a CSTR.
From Reactions to Reactors, Chapter 5. Python version of the listing (a MATLAB twin is in ex_5_5.m).
"""
import numpy as np
Da = 1.0                          # kA CA0 tau, c = CA/CA0
pfr  = lambda c: c/(1 + Da*c)     # 1/c_out = 1/c_in + Da
cstr = lambda c: (-1 + np.sqrt(1 + 4*Da*c))/(2*Da)
                                  # c_in - c = Da c^2
c = cstr(pfr(1.0))
print('PFR first:  X = %.3f' % (1 - c))
c = pfr(cstr(1.0))
print('CSTR first: X = %.3f' % (1 - c))
