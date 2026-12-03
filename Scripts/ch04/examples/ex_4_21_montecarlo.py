# Monte Carlo of Example 4.21 (Figure 4.21): two-step vs one-step Ea
import numpy as np
from scipy.optimize import least_squares
R, Tref = 8.314, 330.0
T = np.array([310, 320, 330, 340, 350.]); t = np.array([0, 2, 5, 10, 15, 20, 30, 45, 60.])
kT = lambda kr, Ea: kr*np.exp(-Ea/R*(1/T - 1/Tref))
rng = np.random.default_rng(1)
E1, E2 = [], []
for it in range(2000):
    C = np.exp(-np.outer(kT(0.05, 85e3), t)) + rng.normal(0, 0.02, (5, 9)); C[:, 0] = 1; C = np.clip(C, 0, None)
    k = []
    for c in C:
        ok = c > 0.05; k.append((t[ok] @ -np.log(c[ok]))/(t[ok] @ t[ok]))
    E1.append(-np.polyfit(1/T, np.log(k), 1)[0]*R/1e3)
    res = lambda p: (np.exp(-np.outer(kT(p[0], p[1]*1e3), t[1:])) - C[:, 1:]).ravel()
    E2.append(least_squares(res, [k[2], E1[-1]], method='lm').x[1])
np.save('mc421.npy', np.array([E1, E2]))
print(np.mean(E1), np.std(E1), np.mean(E2), np.std(E2), np.mean(np.array(E1) < 75))
