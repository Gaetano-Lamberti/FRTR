"""Case 8.5: SO2 + 1/2 O2 = SO3, thermodynamics from Appendix A1 (Tables A1.1, A1.2, Aly-Lee). Helper module."""
import numpy as np
R = 8.314; T0r = 298.15; p0 = 1e5
DATA = {  # dHf kJ/mol, dGf kJ/mol, S J/molK, Aly-Lee C1..C5
 'SO2': (-296.84, -300.12, 248.1, (33.375, 25.864, 932.8, 10.88, 423.7)),
 'O2': (0.0, 0.0, 205.147, (29.103, 10.04, 2526.5, 9.356, 1153.8)),
 'SO3': (-395.72, -370.95, 256.51, (33.408, 49.677, 873.22, 28.563, 393.74)),
 'N2': (0.0, 0.0, 191.609, (29.105, 8.615, 1701.6, 0.103, 909.79)),
}
SP = ['SO2', 'O2', 'SO3', 'N2']; NU = np.array([-1, -0.5, 1, 0])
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
def dH(T): return sum(n * H(s, T) for n, s in zip(NU, SP))
def dG(T): return sum(n * (H(s, T) - T * S(s, T)) for n, s in zip(NU, SP))
def K(T): return np.exp(-dG(T) / (R * T))
