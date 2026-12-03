"""Case 8.4 (ethylbenzene dehydrogenation): thermodynamics from Appendix A1.
Helper module, imported by case_8_4.py and by the figure scripts: cp(T), H(T), dH_j(T), K_j(T)."""
import numpy as np
R = 8.314; T0r = 298.15; p0 = 1e5
# Appendix A1 (Tables A1.1, A1.2): dHf (kJ/mol), dGf (kJ/mol), S (J/mol K); Aly-Lee C1..C5
DATA = {
 'EB': (29.92, 130.73, 360.63, (78.44, 339.9, 1559, 242.6, 702)),
 'ST': (147.4, 213.9, 345.1, (89.3, 215.03, 772, 99.9, 2442)),
 'H2': (0.0, 0.0, 130.571, (27.617, 9.56, 2466, 3.76, 567.6)),
 'BZ': (82.88, 129.6, 269.3, (55.238, 173.38, 764.25, 72.545, 2445.7)),
 'C2H4': (52.51, 68.44, 219.2, (33.38, 94.79, 1596, 55.1, 740.8)),
 'H2O': (-241.818, -228.572, 188.825, (33.363, 26.79, 2610.5, 8.896, 1169)),
}
SP = ['EB', 'ST', 'H2', 'BZ', 'C2H4', 'H2O']
NU = np.array([[-1, 1, 1, 0, 0, 0], [-1, 0, 0, 1, 1, 0]], float)   # reactions x species
def cp(sp, T):
    C1, C2, C3, C4, C5 = DATA[sp][3]
    return C1 + C2 * ((C3 / T) / np.sinh(C3 / T))**2 + C4 * ((C5 / T) / np.cosh(C5 / T))**2
def Hint(sp, T):   # antiderivative of cp
    C1, C2, C3, C4, C5 = DATA[sp][3]
    return C1 * T + C2 * C3 / np.tanh(C3 / T) - C4 * C5 * np.tanh(C5 / T)
def Sint(sp, T):   # antiderivative of cp/T  (DIPPR 107)
    C1, C2, C3, C4, C5 = DATA[sp][3]
    return (C1 * np.log(T) + C2 * ((C3 / T) / np.tanh(C3 / T) - np.log(np.sinh(C3 / T)))
            - C4 * ((C5 / T) * np.tanh(C5 / T) - np.log(np.cosh(C5 / T))))
def H(sp, T): return DATA[sp][0] * 1e3 + Hint(sp, T) - Hint(sp, T0r)          # J/mol
def S(sp, T): return DATA[sp][2] + Sint(sp, T) - Sint(sp, T0r)
def dH(j, T): return sum(NU[j, i] * H(s, T) for i, s in enumerate(SP))
def dG(j, T): return sum(NU[j, i] * (H(s, T) - T * S(s, T)) for i, s in enumerate(SP))
def K(j, T): return np.exp(-dG(j, T) / (R * T))
