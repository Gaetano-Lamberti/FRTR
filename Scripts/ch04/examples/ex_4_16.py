"""Example 4.16 - Homogeneously catalyzed reaction.
From Reactions to Reactors, Chapter 4. Python version of the listing (a MATLAB twin is in ex_4_16.m).
"""
import numpy as np
t = np.array([0, 4, 8, 12, 16, 20, 25, 30, 40.])
CC = np.array([0, .005, .010, .020])        # mol/L
CA = np.array([
 [1, .921, .850, .782, .721, .681, .607, .549, .453],
 [1, .838, .695, .585, .492, .407, .330, .264, .164],
 [1, .760, .576, .428, .324, .244, .167, .121, .064],
 [1, .617, .383, .238, .142, .095, .051, .025, .002]])
kobs = []
for c in CA:                                # one run at a time
    ok = c > 0.05                           # detection limit
    G = np.log(1/c[ok])                     # CA0 = 1
    kobs.append((t[ok] @ G)/(t[ok] @ t[ok]))
kobs = np.array(kobs)
k2, k1 = np.polyfit(CC, kobs, 1)            # Eq. (4.38)
print('k_obs =', kobs.round(4))
print('k1 = %.4f 1/min, k2 = %.2f L/(mol min)' % (k1, k2))
