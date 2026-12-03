"""Example 4.5 - A constant-pressure experiment.
From Reactions to Reactors, Chapter 4. A -> 3R in the gas phase with 50% inert, at constant pressure;
the volume grows to V/V0 = 1.40. Conversion from the expansion factor and directly from the moles.
"""
yA0, VV0 = 0.5, 1.40
nubar = 3 - 1                       # A -> 3R
epsA = nubar * yA0                  # Eq. (4.12)
XA = (VV0 - 1) / epsA               # V/V0 = 1 + epsA XA
print('eps_A = %.2f, X_A = %.2f, C_A/C_A0 = %.2f' % (epsA, XA, (1 - XA) / (1 + epsA * XA)))
# without eps_A: basis 1 mol of feed, n/n0 = V/V0 (constant T and p)
xi = (VV0 - 1) * 1.0 / nubar        # n = n0 + nubar xi
print('via moles: xi = %.2f mol, X_A = xi/n_A0 = %.2f' % (xi, xi / yA0))
