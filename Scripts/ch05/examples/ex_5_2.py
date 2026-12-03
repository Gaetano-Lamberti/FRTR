"""Example 5.2 - CSTR and PFR for a liquid-phase reaction.
From Reactions to Reactors, Chapter 5. Python version of the listing (a MATLAB twin is in ex_5_2.m).
"""
import numpy as np
v0, CA0, X = 10.0, 1.0, 0.90      # L/min, mol/L
# (a) A -> R, first order, kA = k = 0.10 1/min
kA = 0.10
tc = X/(1 - X)/kA                 # CSTR, Eq. (5.8): Da = X/(1-X)
tp = np.log(1/(1 - X))/kA         # PFR,  Da = -ln(1-X)
print('(a) V_CSTR = %.0f L, V_PFR = %.0f L, ratio %.1f'
      % (v0*tc, v0*tp, tc/tp))
# (b) 2A -> R, r = k CA^2, k = 0.050: kA = 2k
kA = 2*0.050
tc = X/(1 - X)**2/(kA*CA0)        # Da = X/(1-X)^2
tp = X/(1 - X)/(kA*CA0)           # Da = X/(1-X)
print('(b) V_CSTR = %.0f L, V_PFR = %.0f L, ratio %.1f'
      % (v0*tc, v0*tp, tc/tp))
