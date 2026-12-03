"""Problem 2.12.

Repeat Example 2.8 assuming that the converter is adiabatic: write the energy balance as an equation
in the outlet temperature, keeping the conversion at 95%, and solve it using the heat capacities at
510 °C for the outlet stream. Is a conversion of 95% compatible with an adiabatic converter? (Hint:
the equilibrium constant decreases with temperature.)

From Reactions to Reactors, Chapter 2; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq
R = 8.314

print('P12: adiabatic SO2 converter (data of Example 2.8)')
Hf = np.array([-296.9, -395.2, 0, 0]) * 1e3; cp440 = np.array([46.23, 0, 31.17, 29.79]); cp510 = np.array([47.03, 66.40, 31.51, 30.00])
n0 = np.array([7.80, 0, 10.80, 81.40]); nuS = np.array([-1, 1, -0.5, 0]); xi = 0.95 * 7.80; n = n0 + nuS * xi
H0 = (n0 * (Hf + cp440 * 415)).sum()
T = 25 + (H0 - (n * Hf).sum()) / (n * cp510).sum()
print(f'  sum n0 H0 = {H0/1e3:.1f} kW, sum n Hf = {(n*Hf).sum()/1e3:.1f} kW, sum n cp = {(n*cp510).sum():.1f} W/K -> T_out = {T:.0f} C ({T+273.15:.0f} K)')
# equilibrium conversion at T_out with the thermodynamic data of Appendix A1 (Aly-Lee heat capacities)
D = {'SO2': (-296.84, -300.12, 248.1, (33.375, 25.864, 932.8, 10.88, 423.7)), 'O2': (0, 0, 205.147, (29.103, 10.04, 2526.5, 9.356, 1153.8)),
     'SO3': (-395.72, -370.95, 256.51, (33.408, 49.677, 873.22, 28.563, 393.74))}
def Hs(s, T):
    C1, C2, C3, C4, C5 = D[s][3]; f = lambda T: C1*T + C2*C3/np.tanh(C3/T) - C4*C5*np.tanh(C5/T)
    return D[s][0] * 1e3 + f(T) - f(298.15)
def Ss(s, T):
    C1, C2, C3, C4, C5 = D[s][3]
    f = lambda T: C1*np.log(T) + C2*((C3/T)/np.tanh(C3/T) - np.log(np.sinh(C3/T))) - C4*((C5/T)*np.tanh(C5/T) - np.log(np.cosh(C5/T)))
    return D[s][2] + f(T) - f(298.15)
def K(T): return np.exp(-sum(v * (Hs(s, T) - T * Ss(s, T)) for s, v in (('SO2', -1), ('O2', -0.5), ('SO3', 1))) / (R * T))
for TK in (T + 273.15, 783.15):
    g = lambda x: x / (1 - x) - K(TK) * np.sqrt((10.80 - 3.9 * x) / (100 - 3.9 * x))   # p = 1 bar
    Xe = brentq(g, 1e-9, 1 - 1e-9); print(f'  T = {TK:.0f} K: K = {K(TK):.2f}, X_e (1 bar) = {Xe:.3f}')
