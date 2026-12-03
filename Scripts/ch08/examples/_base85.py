"""Case 8.5 (SO2 oxidation): feed, illustrative kinetics r = k (C_SO2 - C_SO3/K'), K' = K (y_O2 p/p0)^0.5,
equilibrium extent and adiabatic line. Helper module, imported by case_8_5.py and by Figures 8.10-8.11."""
import numpy as np
from scipy.optimize import brentq
from _thermo85 import SP, NU, cp, H, dH, K, R, p0
P = 1.0e5
nT0 = 1475.0; y0 = np.array([0.08, 0.13, 0.0, 0.79]); n0 = nT0 * y0; a = n0[0]
E = 90e3; T_ref = 700.0; k_ref = 1.0          # s^-1 per unit bed volume (illustrative)
def k(T): return k_ref * np.exp(-E / R * (1 / T - 1 / T_ref))
def flows(xi): return n0 + NU * xi
def Kp(T, xi):
    n = flows(xi); return K(T) * np.sqrt(n[1] / n.sum() * P / p0)
def rate(xi, T):
    n = flows(xi); C = n / n.sum() * P / (R * T)
    return k(T) * (C[0] - C[2] / Kp(T, xi))
def xi_eq(T):
    return brentq(lambda x: x / (a - x) - Kp(T, x), 1e-9, a * (1 - 1e-12))
def ncp(xi, T): return sum(ni * cp(s, T) for ni, s in zip(flows(xi), SP))
def Hf(xi, T): return sum(ni * H(s, T) for ni, s in zip(flows(xi), SP))
def T_ad(xi, Tin, xin=0.0):   # adiabatic line from (xin, Tin)
    Hin = Hf(xin, Tin); return brentq(lambda T: Hf(xi, T) - Hin, 300, 2000)
