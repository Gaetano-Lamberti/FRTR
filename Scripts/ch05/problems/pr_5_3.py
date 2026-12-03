"""Problem 5.3.

The gas-phase reaction 2 A → R, of second order, is carried out in a PFR at constant temperature and
pressure with a feed of 50% A and 50% inert. Compute Da=kACA0τ for 80% conversion, with and without
the change of volume.

From Reactions to Reactors, Chapter 5; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- results
print('P3: 2 A -> R, second order, 50% inert, X = 0.8')
eps = -0.5 * 0.5; X = 0.8
Da = 2 * eps * (1 + eps) * np.log(1 - X) + eps**2 * X + (1 + eps)**2 * X / (1 - X)
Daq = quad(lambda x: (1 + eps * x)**2 / (1 - x)**2, 0, X)[0]
print(f'  eps_A = {eps}, Da = {Da:.2f} (quadrature {Daq:.2f}); without volume change Da = {X/(1-X):.1f}')
