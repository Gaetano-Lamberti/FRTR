"""Case 8.6 (Sabatier system): thermodynamics from Appendix A1. Helper module."""
import numpy as np
R = 8.314; T0r = 298.15
DATA = {
 'CO2': (-393.51, -394.37, 213.677, (29.37, 34.54, 1428, 26.4, 588)),
 'H2': (0.0, 0.0, 130.571, (27.617, 9.56, 2466, 3.76, 567.6)),
 'CO': (-110.53, -137.15, 197.556, (29.108, 8.773, 3085.1, 8.455, 1538.2)),
 'CH4': (-74.52, -50.49, 186.27, (33.298, 79.933, 2086.9, 41.602, 991.96)),
 'H2O': (-241.818, -228.572, 188.825, (33.363, 26.79, 2610.5, 8.896, 1169)),
 'N2': (0.0, 0.0, 191.609, (29.105, 8.615, 1701.6, 0.103, 909.79)),
}
SP = ['CO2', 'H2', 'CO', 'CH4', 'H2O', 'N2']
NU = np.array([[-1, -4, 0, 1, 2, 0], [0, -3, -1, 1, 1, 0], [-1, -1, 1, 0, 1, 0]], float)
def cp(sp, T):
    C1, C2, C3, C4, C5 = DATA[sp][3]
    return C1 + C2 * ((C3 / T) / np.sinh(C3 / T))**2 + C4 * ((C5 / T) / np.cosh(C5 / T))**2
def Hint(sp, T):
    C1, C2, C3, C4, C5 = DATA[sp][3]
    return C1 * T + C2 * C3 / np.tanh(C3 / T) - C4 * C5 * np.tanh(C5 / T)
def Sint(sp, T):
    C1, C2, C3, C4, C5 = DATA[sp][3]
    return (C1 * np.log(T) + C2 * ((C3 / T) / np.tanh(C3 / T) - np.log(np.sinh(C3 / T)))
            - C4 * ((C5 / T) * np.tanh(C5 / T) - np.log(np.cosh(C5 / T))))
def H(sp, T): return DATA[sp][0] * 1e3 + Hint(sp, T) - Hint(sp, T0r)
def S(sp, T): return DATA[sp][2] + Sint(sp, T) - Sint(sp, T0r)
def dH(j, T): return sum(NU[j, i] * H(s, T) for i, s in enumerate(SP))
def dG(j, T): return sum(NU[j, i] * (H(s, T) - T * S(s, T)) for i, s in enumerate(SP))
def K(j, T): return np.exp(-dG(j, T) / (R * T))
