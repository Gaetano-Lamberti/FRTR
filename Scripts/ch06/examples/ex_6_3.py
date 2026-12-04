"""Example 6.3 - Maximum of the intermediate.
From Reactions to Reactors, Chapter 6. Python version of the listing (a MATLAB twin is in ex_6_3.m).
"""
import numpy as np
k1, k2 = 0.20, 0.10               # 1/min
# PFR (or batch), Eq. (6.14)
t = np.log(k2/k1)/(k2 - k1)
CR = (k1/k2)**(k2/(k2 - k1))
print('PFR:  tau = %.2f min, CR/CA0 = %.3f, XA = %.2f'
      % (t, CR, 1 - np.exp(-k1*t)))
# CSTR, Eq. (6.15)
t = 1/np.sqrt(k1*k2)
CR = 1/(np.sqrt(k2/k1) + 1)**2
print('CSTR: tau = %.2f min, CR/CA0 = %.3f, XA = %.3f'
      % (t, CR, 1 - 1/(1 + k1*t)))
