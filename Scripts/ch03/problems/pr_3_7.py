"""Problem 3.7.

The decomposition of dinitrogen pentoxide, 2 N2O5 → 4 NO2 + O2, is first order. Propose a mechanism
consistent with this observation, using the PSSH for the intermediates NO3 and NO.

From Reactions to Reactors, Chapter 3; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np, warnings
from scipy.optimize import fsolve
warnings.filterwarnings('ignore')
R = 8.314

print('P7: N2O5 (Ogg mechanism) - numerical check of the PSSH result')
k1, km1, k2, k3 = 0.8, 2.0, 0.3, 5.0; C = 1.3
def res(z):
    NO3, NO = np.exp(z)
    r1, rm1, r2, r3 = k1 * C, km1 * NO3 * 0.7, k2 * 0.7 * NO3, k3 * NO * NO3   # C_NO2 = 0.7 (arbitrary)
    return [r1 - rm1 - r2 - r3, r2 - r3]
NO3, NO = np.exp(fsolve(res, [0, 0], xtol=1e-14)); CNO2 = 0.7
rN2O5 = -(k1 * C - km1 * NO3 * CNO2)
print(f'  -R_N2O5 (mechanism) = {-rN2O5:.6f};  2 k1 k2 C/(k-1 + 2 k2) = {2*k1*k2*C/(km1+2*k2):.6f}')
