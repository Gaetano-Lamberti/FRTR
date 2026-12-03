"""Example 4.22 - Activation energies of the series–parallel system.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_22.m).
"""
import numpy as np
R, T1, T2 = 8.314, 300.0, 330.0
k = {'R1': (0.483, 0.952, 0.005, 0.012),    # k(300), k(330), se
     'R2': (0.959, 2.90, 0.025, 0.11)}      # 95% half-widths
for name, (k1, k2, h1, h2) in k.items():
    d = 1/T1 - 1/T2
    Ea = R*np.log(k2/k1)/d                  # Eq. (3.18)
    hE = R/d*np.hypot(h1/k1, h2/k2)          # Eq. (4.46)
    k0 = k1*np.exp(Ea/(R*T1))
    print('%s: Ea = %.1f +- %.1f kJ/mol, k0 = %.3g L/(mol min)'
          % (name, Ea/1e3, hE/1e3, k0))
