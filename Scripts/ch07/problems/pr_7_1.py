"""Problem 7.1.

Compute the adiabatic temperature rise of the reaction of Example 7.1 when the feed is diluted to
1.0 mol L−1, and the time for 90% conversion in an adiabatic batch reactor.

From Reactions to Reactors, Chapter 7; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import numpy as np, json

# ---- results
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
print('P1: CA0 = 1.0 mol/L')
dT = 150e3 * 1.0 / 4000; t = quad(lambda X: 1 / (k(300 + dT * X) * (1 - X)), 0, 0.9)[0]
print(f'  dT_ad = {dT:.1f} K, adiabatic batch to 90%: t = {t:.1f} min (isothermal {np.log(10)/k(300):.0f} min)')

# ---- details of the written solution
k = lambda T: 0.010 * np.exp(-70e3 / R * (1 / T - 1 / 300))
res = {}
# P1
dT = 37.5; tad = quad(lambda X: 1 / (k(300 + dT * X) * (1 - X)), 0, 0.9)[0]
res['P1'] = dict(dT=dT, Tf=300 + dT * 0.9, tad=tad, tad75=quad(lambda X: 1 / (k(300 + 75 * X) * (1 - X)), 0, 0.9)[0], tiso=np.log(10) / 0.01)
for a, v in res.items():
    print(a, v)
