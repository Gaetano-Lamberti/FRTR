"""Case 8.6: M5 LHHW kinetics of the Sabatier reaction (Celoria et al. 2025) and isothermal PFR. Helper module."""
import numpy as np
from scipy.integrate import solve_ivp
from _thermo86 import K, NU, H
R = 8.314; T0 = 598.0; P = 5.0
F0 = np.array([11.2, 45.92, 0, 0, 0, 88.8]) / 3.6
kT0 = (0.387, 1.50, 0.308); EA = (91.0e3, 65.4e3, 93.8e3)
KT0 = dict(H2=0.171, CO=2.45, H2O=16.8, CH4=0.0677); DHA = dict(H2=-6.88e3, CO=-16.2e3, H2O=-30.5e3, CH4=40.9e3)
def par(T):
    k = [kk * np.exp(-E / R * (1 / T - 1 / T0)) for kk, E in zip(kT0, EA)]
    Ka = {s: KT0[s] * np.exp(-DHA[s] / R * (1 / T - 1 / T0)) for s in KT0}
    return k, Ka, [K(j, T) for j in range(3)]
def rates(F, T, frozen=False, pr=None):
    k, Ka, Kj = pr or par(T)
    p = np.maximum(P * F / F.sum(), 1e-30); pCO2, pH2, pCO, pCH4, pH2O = p[:5]
    Q1 = pCH4 * pH2O**2 / (pCO2 * pH2**4); Q2 = pCH4 * pH2O / (pCO * pH2**3); Q3 = pCO * pH2O / (pCO2 * pH2)
    if frozen:
        pH2in = P * F0[1] / F0.sum(); D2 = (1 + np.sqrt(Ka['H2'] * pH2in))**2
    else:
        D2 = (1 + np.sqrt(Ka['H2'] * pH2) + Ka['CO'] * pCO + Ka['H2O'] * pH2O / pH2 + Ka['CH4'] * pCH4)**2
    return np.array([k[0] * pCO2 * np.sqrt(pH2) * (1 - Q1 / Kj[0]), k[1] * pCO * np.sqrt(pH2) * (1 - Q2 / Kj[1]), k[2] * pCO2 * (1 - Q3 / Kj[2])]) / D2, D2
def pfr(T, frozen=False, Wend=1e6, F0_=F0):
    pr = par(T)
    f = lambda W, F: NU.T @ rates(F, T, frozen, pr)[0]
    return solve_ivp(f, (0, Wend), F0_ + np.array([0, 0, 1e-12, 1e-12, 1e-12, 0]), method='LSODA', rtol=1e-10, atol=1e-14, dense_output=True)
def W_for(s, X, F0_=F0):
    W = np.geomspace(1e-3, s.t[-1], 8000); Xs = 1 - s.sol(W)[0] / F0_[0]
    return float(np.interp(X, Xs, W)) if Xs[-1] > X else None
