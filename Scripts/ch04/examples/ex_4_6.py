"""Example 4.6 - Integral method.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_6.m).
"""
import numpy as np
t = np.array([0, 5, 10, 15, 20, 30, 40, 60])
p = np.array([8.00, 9.59, 11.03, 12.32, 13.49, 15.48, 17.09, 19.46]) * 1e3
RT = 8.314 * 428
CA = (3*p[0] - p) / (2*RT)                 # mol/m3
def origin_fit(x, y):                       # y = b x, Eq. (4.24)
    b = (x @ y) / (x @ x)
    res = y - b*x
    R2 = 1 - (res @ res) / ((y - y.mean()) @ (y - y.mean()))
    return b, res, R2
for name, G in [('1st', np.log(CA[0]/CA)), ('2nd', 1/CA - 1/CA[0])]:
    b, res, R2 = origin_fit(t, G)
    print(name, 'k = %.4g' % b, ' R2 = %.3f' % R2)
    print('    residuals:', res.round(4))
