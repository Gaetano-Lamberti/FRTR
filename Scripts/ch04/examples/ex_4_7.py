"""Example 4.7 - Differential method with one and two concentrations.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_7.m).
"""
import numpy as np
from scipy.stats import t as student
def cdiff(t, y):                            # centered differences, Eq. (4.8)
    dm, dp = t[1:-1] - t[:-2], t[2:] - t[1:-1]
    return (dp*(y[1:-1]-y[:-2])/dm + dm*(y[2:]-y[1:-1])/dp) / (dm+dp)
def linfit(X, y):                           # beta, 95% half-widths
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    N, p = X.shape; s2 = np.sum((y - X@b)**2) / (N - p)
    se = np.sqrt(s2 * np.diag(np.linalg.inv(X.T @ X)))
    return b, student.ppf(0.975, N - p) * se
# (a) DTBP data of Example 4.2
t = np.array([0, 5, 10, 15, 20, 30, 40, 60.])
p = np.array([8.00, 9.59, 11.03, 12.32, 13.49, 15.48, 17.09, 19.46]) * 1e3
CA = (3*p[0] - p) / (2*8.314*428)
r = -cdiff(t, CA)[:6]; C = CA[1:7]          # t = 5 ... 40 min
X = np.column_stack([np.ones(6), np.log(C)])
b, hw = linfit(X, np.log(r))
print('(a) n = %.3f +- %.3f, k = %.4f' % (b[1], hw[1], np.exp(b[0])))
# (b) R1 of Example 4.1, r1 = k1 CA^a CB^b
t  = np.array([0, .5, 1, 1.5, 2, 3, 4, 6, 8, 10])
CA = np.array([1, .806, .663, .571, .493, .381, .287, .173, .107, .065])
CB = np.array([1, .811, .711, .640, .598, .552, .530, .498, .480, .477])
r1 = -cdiff(t, CA); A, Bc = CA[1:-1], CB[1:-1]
X = np.column_stack([np.ones(8), np.log(A), np.log(Bc)])
b, hw = linfit(X, np.log(r1))
print('(b) alpha = %.2f+-%.2f  beta = %.2f+-%.2f  k1 = %.2f'
      % (b[1], hw[1], b[2], hw[2], np.exp(b[0])))
print('    alpha=beta=1: k1 =', np.exp(np.mean(np.log(r1/(A*Bc)))).round(2))
