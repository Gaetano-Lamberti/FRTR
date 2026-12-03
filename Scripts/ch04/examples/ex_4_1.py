"""Example 4.1 - Unmeasured concentrations from the reaction invariants.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_1.m).
"""
import numpy as np
t  = np.array([0, .5, 1, 1.5, 2, 3, 4, 6, 8, 10])
CA = np.array([1, .806, .663, .571, .493, .381, .287, .173, .107, .065])
CB = np.array([1, .811, .711, .640, .598, .552, .530, .498, .480, .477])
CC = np.array([0, .185, .258, .293, .292, .263, .231, .178, .140, .121])
nu = np.array([[-1, 0], [-1, 1], [1, -2], [0, 1]])  # A,B,C,D
C0 = np.array([1., 1., 0., 0.])
m = [0, 2]                          # measured species: A, C
print('det(nu_m) =', np.linalg.det(nu[m]))
Cm = np.vstack([CA, CC])
xi = np.linalg.solve(nu[m], Cm - C0[m, None])   # xi/V
C = C0[:, None] + nu @ xi           # all species
print('xi1/V:', xi[0].round(3))
print('CD   :', C[3].round(3))
print('max |CB,calc - CB,meas| =', abs(C[1] - CB).max().round(3))
