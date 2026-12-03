"""Example 4.15 - Reversible second-order reaction.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_15.m).
"""
import numpy as np
t = np.array([0, 2, 4, 6, 8, 10, 13, 16, 20, 25, 30.])
CA = np.array([12.03, 11.01, 10.08, 9.34, 8.75, 8.21,
               7.52, 6.82, 6.30, 5.77, 5.44])
C0, KC = 12.03, 4.0
x = C0 - CA                                 # xi/V = CR
xe = C0*np.sqrt(KC)/(1 + np.sqrt(KC))       # xi_e/V
G = xe/(2*C0*(C0 - xe))*np.log(
    (xe - (2*xe/C0 - 1)*x)/(xe - x))        # (4.37)
kf = (t @ G)/(t @ t)
print('integral:     kf = %.3g, kb = %.3g' % (kf, kf/KC))
r = -np.gradient(CA, t)[1:-1]; A, R = CA[1:-1], x[1:-1]
X = np.column_stack([A**2, -R**2])          # kf, kb free
print('differential: kf, kb =',
      np.linalg.lstsq(X, r, rcond=None)[0].round(5))
z = A**2 - R**2/KC                          # KC known
print('differential: kf = %.3g (KC known)' % ((z @ r)/(z @ z)))
