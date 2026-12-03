"""Case 8.7 (series-parallel reactions of the written test in a tubular reactor): rate constants fitted to the
batch data at 300 and 330 K (Table 8.10), Arrhenius parameters, PFR model (isothermal, cooled, adiabatic) and
explicit Euler. Helper module, imported by case_8_7.py and by Figures 8.13-8.14."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
R = 8.314
# ---- batch data (C_A, C_B, C_C in mol/L), CA0 = CB0 = 1 mol/L, and least-squares fit of k1, k2
tdat = np.array([0, .5, 1, 1.5, 2, 3, 4, 6, 8, 10.])
DATA = {300: np.array([[1.000, .806, .663, .571, .493, .381, .287, .173, .107, .065],
                       [1.000, .811, .711, .640, .598, .552, .530, .498, .480, .477],
                       [0.000, .185, .258, .293, .292, .263, .231, .178, .140, .121]]),
        330: np.array([[1.000, .679, .498, .359, .280, .170, .103, .039, .018, .009],
                       [1.000, .711, .631, .579, .554, .515, .506, .481, .473, .487],
                       [0.000, .245, .241, .218, .187, .144, .116, .073, .052, .041]])}
def batch(kk):
    f = lambda t_, y: [-kk[0] * y[0] * y[1], -kk[0] * y[0] * y[1] + kk[1] * y[2]**2, kk[0] * y[0] * y[1] - 2 * kk[1] * y[2]**2]
    return solve_ivp(f, (0, 10), [1, 1, 0], t_eval=tdat, rtol=1e-10, atol=1e-12).y
fit = {}
for Tf in (300, 330):
    res = least_squares(lambda kk: (batch(kk) - DATA[Tf])[:, 1:].ravel(), [0.5, 1.0])
    J = res.jac; s2 = (res.fun**2).sum() / (res.fun.size - 2); cov = s2 * np.linalg.inv(J.T @ J)
    fit[str(Tf)] = dict(k=res.x.tolist(), se=np.sqrt(np.diag(cov)).tolist(), rms=float(np.sqrt((res.fun**2).mean())))
for j in (1, 2):
    kk = [fit['300']['k'][j - 1], fit['330']['k'][j - 1]]
    Ej = R * np.log(kk[1] / kk[0]) / (1 / 300 - 1 / 330); fit[f'E{j}'] = Ej; fit[f'k0{j}'] = kk[0] * np.exp(Ej / (R * 300))
k01, E1, k02, E2 = fit['k01'], fit['E1'], fit['k02'], fit['E2']          # L/(mol min), J/mol
# ---- tubular reactor
def k(T): return (k01 * np.exp(-E1 / (R * T)) * 1e-3 / 60, k02 * np.exp(-E2 / (R * T)) * 1e-3 / 60)   # m3/(mol s)
P = 40e5; F0t = 0.1; F0 = np.array([0.25, 0.25, 0, 0, 0.5]) * F0t        # A B C D I, mol/s
cp = np.array([40, 30, 70, 110, 29.]); dH = np.array([-10e3, -5e3])
NU = np.array([[-1, -1, 1, 0, 0], [0, 1, -2, 1, 0]], float)
Din = 0.100; Ac = np.pi * Din**2 / 4; U = 8.0; Tj = 300.0; T0 = 300.0
def rates(F, T):
    C = F / F.sum() * P / (R * T); k1, k2 = k(T)
    return np.array([k1 * C[0] * C[1], k2 * C[2]**2]), C
def rhs(z, y, mode):
    F, T = y[:5], y[5]
    r, C = rates(F, T)
    dF = Ac * NU.T @ r
    if mode == 'iso': return np.append(dF, 0.0)
    q = U * np.pi * Din * (Tj - T) if mode == 'cool' else 0.0
    dT = (Ac * (-dH) @ r + q) / (F @ cp)
    return np.append(dF, dT)
def pfr(mode, L=30, n=3001):
    z = np.linspace(0, L, n)
    s = solve_ivp(rhs, (0, L), np.append(F0, T0), args=(mode,), t_eval=z, rtol=1e-10, atol=1e-13, method='LSODA')
    return z, s.y
def euler(mode, dz, L):
    y = np.append(F0, T0); out = [np.append(0, y)]
    for i in range(int(round(L / dz))):
        y = y + dz * rhs(0, y, mode); out.append(np.append((i + 1) * dz, y))
    return np.array(out)
