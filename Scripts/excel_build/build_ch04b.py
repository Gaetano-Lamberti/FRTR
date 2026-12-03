"""Excel workbooks of Chapter 4, examples 4.13-4.22."""
from ch04_tools import *
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import least_squares

CH = 'ch04'
g = lambda f: (lambda i, r, r0, r1: f.format(r=r, r0=r0))
inner = lambda f: (lambda i, r, r0, r1: f.format(r=r, r0=r0) if r0 < r < r1 else '')
cdc = lambda col: (lambda i, r, r0, r1: ('=-(' + cd('A', col, r)[1:] + ')') if r0 < r < r1 else '')


def simpson(fx, a, b, N=20):
    """Simpson formula as an Excel expression; fx(x_expr) returns the integrand as text"""
    h = '((%s-%s)/%d)' % (b, a, N)
    terms = []
    for j in range(N + 1):
        w = 1 if j in (0, N) else (4 if j % 2 else 2)
        terms.append('%d*%s' % (w, fx('(%s+%d*%s)' % (a, j, h))))
    return '%s/3*(%s)' % (h, '+'.join(terms))


# ---------------- Example 4.13
t = [0, 2, 4, 6, 8, 10, 14, 18, 24, 30]; CA = [8.02, 7.23, 6.55, 5.89, 5.72, 5.35, 4.74, 4.46, 4.00, 3.67]
v = [1, .890, .841, .814, .792, .782, .762, .754, .742, .734]
b = Book(CH, 'ex_4_13', 'Example 4.13 - Third order, 2 A + B -> R', 'r = k CA² CB, CA0 = 2 CB0; constant-V run (CA) and constant-p run (V/V0); n0 = 24.06 mol, V0 = 1 m3',
         [('Solution', 'G1 = (1/CA² − 1/CA0²)/2, Eq. (4.35); G2 = ∫ (1 − ξ/n0)²/[(nA0 − 2ξ)²(nB0 − ξ)] dξ by Simpson\'s rule (20 intervals) in each cell')])
s = b.sheet('Solution', 'Example 4.13', '')
s.rows([('n0', 24.06, 'mol', '', 'n0', 'in'), ('nA0', 16.04, 'mol', '', 'nA0', 'in'), ('nB0', 8.02, 'mol', '', 'nB0', 'in')], fmt='0.00')
fx = lambda x: '(1-%s/n0)^2/((nA0-2*%s)^2*(nB0-%s))' % (x, x, x)
r0, r1 = data_table(s, ['t (min)', 'CA', 'V/V0', 'G1', 'ξ = n0 (1 − V/V0)', 'G2', 'r', 'ln CA', 'ln r', 'CA³'], [t, CA, v], fmt='0.000000', extra=[
    g('=0.5*(1/B{r}^2-1/B${r0}^2)'), g('=n0*(1-C{r})'), lambda i, r, r0, r1: '=' + simpson(fx, '0', 'E%d' % r), cdc('B'),
    inner('=LN(B{r})'), inner('=LN(G{r})'), inner('=B{r}^3')])
i0, i1 = r0 + 1, r1 - 1
s.rows([('k, integral (CA data)', origin(rng('A', r0, r1), rng('D', r0, r1)), '', '', 'kI1', 'res'), ('k, integral (V data)', origin(rng('A', r0, r1), rng('F', r0, r1)), '', '', 'kI2', 'res'),
        ('n, differential', linest(rng('I', i0, i1), rng('H', i0, i1), 1, 1), '-', '', 'nD', 'res'),
        ('k (n = 3), differential', '=SUMPRODUCT(%s,%s)/SUMSQ(%s)' % (rng('J', i0, i1), rng('G', i0, i1), rng('J', i0, i1)), '', '', 'kD', 'res')], fmt='0.000000')
b.check('kI1', 0.0009816, 3e-3); b.check('kI2', 0.0009549, 3e-3); b.check('nD', 3.1, 2e-2); b.check('kD', 0.00101, 5e-3); b.save()

# ---------------- Example 4.14
t = [0, 1, 2, 3, 4, 6, 8, 10, 13, 16, 20]; CA = [24.06, 20.68, 18.21, 15.80, 13.94, 11.51, 9.74, 8.36, 7.30, 7.03, 6.24]
b = Book(CH, 'ex_4_14', 'Example 4.14 - Reversible first-order reaction A = R', 'KC = 3 known; integral method (Eq. 4.36) and differential method (two constants)')
s = b.sheet('Solution', 'Example 4.14', 'Integral: −ln(1 − ξ/ξe) = (kf + kb) t, points with ξ/ξe < 0.98; differential: r = kf CA − kb CR with LINEST without intercept.')
s.rows([('CA0', 24.06, 'mol/m3', '', 'C0', 'in'), ('KC', 3, '-', '', 'KC', 'in'), ('ξe/V', '=KC/(1+KC)*C0', 'mol/m3', '', 'xie', 'calc')], fmt='0.000')
r0, r1 = data_table(s, ['t (min)', 'CA', 'ξ/V = CR', 'used (ξ/ξe < 0.98)', 'G (used points)', 't (used points)', 'r', 'CA', '−CR'], [t, CA], fmt='0.0000', extra=[
    g('=C0-B{r}'), g('=IF(C{r}/xie<0.98,1,0)'), g('=IF(D{r}=1,-LN(1-C{r}/xie),"")'), g('=IF(D{r}=1,A{r},"")'), cdc('B'), inner('=B{r}'), inner('=-C{r}')])
i0, i1 = r0 + 1, r1 - 1
s.rows([('kf + kb', '=SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s)' % (rng('F', r0, r1), rng('E', r0, r1), rng('F', r0, r1), rng('F', r0, r1)), '1/min', '', 'ssum', 'res'),
        ('kf, integral', '=ssum*KC/(1+KC)', '1/min', '', 'kfI', 'res'), ('kb, integral', '=ssum/(1+KC)', '1/min', '', 'kbI', 'res'),
        ('kf, differential', linest(rng('G', i0, i1), 'H%d:I%d' % (i0, i1), 1, 2, 'FALSE'), '1/min', 'LINEST, no intercept', 'kfD', 'res'),
        ('kb, differential', linest(rng('G', i0, i1), 'H%d:I%d' % (i0, i1), 1, 1, 'FALSE'), '1/min', '', 'kbD', 'res'), ('KC = kf/kb', '=kfD/kbD', '-', '', 'KCD', 'res')], fmt='0.0000')
b.check('kfI', 0.145, 3e-3); b.check('kbI', 0.048, 1e-2); b.check('kfD', 0.153, 3e-3); b.check('KCD', 3.00, 3e-3); b.save()

# ---------------- Example 4.15
t = [0, 2, 4, 6, 8, 10, 13, 16, 20, 25, 30]; CA = [12.03, 11.01, 10.08, 9.34, 8.75, 8.21, 7.52, 6.82, 6.30, 5.77, 5.44]
b = Book(CH, 'ex_4_15', 'Example 4.15 - Reversible second-order reaction 2 A = R + S', 'KC = 4; integral method (Eq. 4.37) and differential method')
s = b.sheet('Solution', 'Example 4.15', 'ξ/V = CA0 − CA; r = kf CA² − kb CR CS.')
s.rows([('CA0', 12.03, 'mol/m3', '', 'C0', 'in'), ('KC', 4, '-', '', 'KC', 'in'), ('ξe/V', '=C0*SQRT(KC)/(1+SQRT(KC))', 'mol/m3', '', 'xe', 'calc')], fmt='0.000')
r0, r1 = data_table(s, ['t (min)', 'CA', 'x = ξ/V', 'G', 'r', 'CA²', '−CR²', 'z = CA² − CR²/KC'], [t, CA], fmt='0.000000', extra=[
    g('=C0-B{r}'), g('=xe/(2*C0*(C0-xe))*LN((xe-(2*xe/C0-1)*C{r})/(xe-C{r}))'), cdc('B'), inner('=B{r}^2'), inner('=-(C{r}^2)'), inner('=B{r}^2-C{r}^2/KC')])
i0, i1 = r0 + 1, r1 - 1
s.rows([('kf, integral', origin(rng('A', r0, r1), rng('D', r0, r1)), 'm3/(mol min)', '', 'kfI', 'res'), ('kb = kf/KC', '=kfI/KC', 'm3/(mol min)', '', 'kbI', 'res'),
        ('kf, differential (kf, kb free)', linest(rng('E', i0, i1), 'F%d:G%d' % (i0, i1), 1, 2, 'FALSE'), '', '', 'kfD', 'res'),
        ('kb, differential (kf, kb free)', linest(rng('E', i0, i1), 'F%d:G%d' % (i0, i1), 1, 1, 'FALSE'), '', '', 'kbD', 'res'),
        ('kf, differential (KC known)', '=SUMPRODUCT(%s,%s)/SUMSQ(%s)' % (rng('H', i0, i1), rng('E', i0, i1), rng('H', i0, i1)), '', '', 'kfK', 'res')], fmt='0.000000')
b.check('kfI', 0.004, 1e-2); b.check('kfD', 0.00403, 3e-3); b.check('kbD', 0.00091, 1e-2); b.check('kfK', 0.00405, 3e-3); b.save()

# ---------------- Example 4.16
t = [0, 4, 8, 12, 16, 20, 25, 30, 40]; CCat = [0, .005, .010, .020]
CAr = [[1, .921, .850, .782, .721, .681, .607, .549, .453], [1, .838, .695, .585, .492, .407, .330, .264, .164],
       [1, .760, .576, .428, .324, .244, .167, .121, .064], [1, .617, .383, .238, .142, .095, .051, .025, .002]]
b = Book(CH, 'ex_4_16', 'Example 4.16 - Catalyzed and uncatalyzed paths', 'k_obs = k1 + k2 C_cat, Eq. (4.38): one first-order run for each catalyst concentration')
s = b.sheet('Solution', 'Example 4.16', 'Each run: ln(1/CA) against t through the origin, points with CA > 0.05 only; then LINEST of k_obs on C_cat.')
cols = [t] + CAr
lab = ['t (min)'] + ['CA, Ccat = %g' % c for c in CCat] + ['t used, run %d' % (j + 1) for j in range(4)] + ['G, run %d' % (j + 1) for j in range(4)]
ext = [(lambda i, r, r0, r1, L=L: '=IF(%s%d>0.05,A%d,"")' % (L, r, r)) for L in 'BCDE'] + [(lambda i, r, r0, r1, L=L: '=IF(%s%d>0.05,-LN(%s%d),"")' % (L, r, L, r)) for L in 'BCDE']
r0, r1 = data_table(s, lab, cols, fmt='0.0000', extra=ext)
rows = []
s.header(['C_cat (mol/L)', 'k_obs (1/min)'], row=s.r); rk = s.r + 1
for j in range(4):
    tc, gc = 'FGHI'[j], 'JKLM'[j]
    s.ws.cell(rk + j, 1, CCat[j]).font = fBlue
    c = s.ws.cell(rk + j, 2, '=SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s)' % (rng(tc, r0, r1), rng(gc, r0, r1), rng(tc, r0, r1), rng(tc, r0, r1))); c.number_format = '0.0000'; c.fill = RES
s.r = rk + 5
s.rows([('k2', linest('B%d:B%d' % (rk, rk + 3), 'A%d:A%d' % (rk, rk + 3), 1, 1), 'L/(mol min)', 'slope', 'k2c', 'res'),
        ('k1', linest('B%d:B%d' % (rk, rk + 3), 'A%d:A%d' % (rk, rk + 3), 1, 2), '1/min', 'intercept', 'k1c', 'res')], fmt='0.0000')
b.check('k1c', 0.0200, 5e-3); b.check('k2c', 4.97, 3e-3); b.check("'Solution'!B%d" % (rk + 3), 0.1193, 3e-3); b.save()

# ---------------- Example 4.17
t = [0, 2, 4, 6, 7, 8, 9, 10, 12, 14, 17, 20]; CA = [1.000, .969, .879, .713, .599, .466, .342, .237, .099, .037, .011, .005]
b = Book(CH, 'ex_4_17', 'Example 4.17 - Autocatalytic reaction A + R -> 2 R', 'CA0 = 1.00, CR0 = 0.02 mol/L; Eq. (4.39)')
s = b.sheet('Solution', 'Example 4.17', 'CA + CR = C0 (invariant); G = ln(CA0 CR/(CA CR0))/C0 = k t.')
s.rows([('CA0', 1.00, 'mol/L', '', 'CA0', 'in'), ('CR0', 0.02, 'mol/L', '', 'CR0', 'in'), ('C0 = CA0 + CR0', '=CA0+CR0', 'mol/L', '', 'C0', 'calc')], fmt='0.000')
r0, r1 = data_table(s, ['t (min)', 'CA', 'CR', 'G', 'r', 'CA CR'], [t, CA], fmt='0.0000', extra=[g('=C0-B{r}'), g('=LN(CA0*C{r}/(B{r}*CR0))/C0'), cdc('B'), inner('=B{r}*C{r}')])
i0, i1 = r0 + 1, r1 - 1
s.rows([('k, integral', origin(rng('A', r0, r1), rng('D', r0, r1)), 'L/(mol min)', '', 'kI', 'res'),
        ('k, differential', '=SUMPRODUCT(%s,%s)/SUMSQ(%s)' % (rng('F', i0, i1), rng('E', i0, i1), rng('F', i0, i1)), 'L/(mol min)', '', 'kD', 'res'),
        ('t of the maximum rate', '=LN(CA0/CR0)/(C0*kD)', 'min', 'CA = CR', 'tmax', 'res')], fmt='0.000')
b.check('kI', 0.484, 3e-3); b.check('kD', 0.496, 3e-3); b.check('tmax', 7.7, 1e-2); b.save()

# ---------------- Example 4.18
t = [0, 1, 2, 3, 4, 6, 8, 10, 13, 16, 20, 25, 30]; CA = [1, .811, .673, .552, .448, .303, .209, .140, .077, .044, .015, .011, .000]
CR = [0, .181, .301, .380, .440, .499, .495, .470, .389, .331, .242, .145, .093]
b = Book(CH, 'ex_4_18', 'Example 4.18 - Reactions in series A -> R -> S', 'k1 from A (Eq. 4.30), k2 from CS = k2 ∫CR dt (Eq. 4.41) with the trapezoidal rule')
s = b.sheet('Solution', 'Example 4.18', '')
r0, r1 = data_table(s, ['t (min)', 'CA', 'CR', 'CS = 1 − CA − CR', 't (CA > 0.05)', 'ln(1/CA)', '∫CR dt'], [t, CA, CR], fmt='0.0000', extra=[
    g('=1-B{r}-C{r}'), g('=IF(B{r}>0.05,A{r},"")'), g('=IF(B{r}>0.05,-LN(B{r}),"")'),
    lambda i, r, r0, r1: 0 if r == r0 else '=G%d+(A%d-A%d)*(C%d+C%d)/2' % (r - 1, r, r - 1, r, r - 1)])
s.rows([('k1', '=SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s)' % (rng('E', r0, r1), rng('F', r0, r1), rng('E', r0, r1), rng('E', r0, r1)), '1/min', '', 'k1s', 'res'),
        ('k2', origin(rng('G', r0, r1), rng('D', r0, r1)), '1/min', 'CS against ∫CR dt', 'k2s', 'res'),
        ('t of max CR', '=LN(k2s/k1s)/(k2s-k1s)', 'min', '', 'tmx', 'res'), ('CR,max', '=(k1s/k2s)^(k2s/(k2s-k1s))', 'mol/L', '', 'CRmx', 'res')], fmt='0.0000')
b.check('k1s', 0.197, 3e-3); b.check('k2s', 0.0996, 3e-3); b.check('tmx', 7.0, 1e-2); b.check('CRmx', 0.50, 1e-2); b.save()

# ---------------- Example 4.19
t = [0, 2, 4, 6, 8, 10, 13, 16, 20, 25, 30]; CA = [1, .783, .619, .484, .384, .311, .212, .150, .088, .046, .030]
CR = [0, .146, .252, .343, .408, .475, .523, .570, .605, .642, .650]; CS = [0, .073, .127, .162, .210, .243, .273, .286, .301, .320, .316]
b = Book(CH, 'ex_4_19', 'Example 4.19 - Parallel reactions A -> R, A -> S', 'k1 + k2 from A (Eq. 4.42), k1/k2 from CR against CS (Eq. 4.43)')
s = b.sheet('Solution', 'Example 4.19', '')
r0, r1 = data_table(s, ['t (min)', 'CA', 'CR', 'CS', 't (CA > 0.05)', 'ln(1/CA)', 'CA + CR + CS − 1'], [t, CA, CR, CS], fmt='0.0000', extra=[
    g('=IF(B{r}>0.05,A{r},"")'), g('=IF(B{r}>0.05,-LN(B{r}),"")'), g('=B{r}+C{r}+D{r}-1')])
s.rows([('k1 + k2', '=SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s)' % (rng('E', r0, r1), rng('F', r0, r1), rng('E', r0, r1), rng('E', r0, r1)), '1/min', '', 'ksum', 'res'),
        ('k1/k2', origin(rng('D', r0, r1), rng('C', r0, r1)), '-', 'CR against CS', 'q_', 'res'), ('k2', '=ksum/(1+q_)', '1/min', '', 'k2p', 'res'),
        ('k1', '=ksum-k2p', '1/min', '', 'k1p', 'res'), ('max |CA + CR + CS − 1|', '=MAX(MAX(%s),-MIN(%s))' % (rng('G', r0, r1), rng('G', r0, r1)), 'mol/L', 'experimental error', None, 'calc')], fmt='0.0000')
b.check('ksum', 0.1198, 3e-3); b.check('q_', 2.00, 3e-3); b.check('k1p', 0.0798, 3e-3); b.save()

# ---------------- Example 4.20: ODE model fitted with Solver (RK4 in the sheet)
tdat = np.array([0, .5, 1, 1.5, 2, 3, 4, 6, 8, 10])
DATA = {300: [[1, .806, .663, .571, .493, .381, .287, .173, .107, .065], [1, .811, .711, .640, .598, .552, .530, .498, .480, .477],
              [0, .185, .258, .293, .292, .263, .231, .178, .140, .121]],
        330: [[1, .679, .498, .359, .280, .170, .103, .039, .018, .009], [1, .711, .631, .579, .554, .515, .506, .481, .473, .487],
              [0, .245, .241, .218, .187, .144, .116, .073, .052, .041]]}


def model(k, te=tdat):
    f = lambda _, C: [-k[0] * C[0] * C[1], -k[0] * C[0] * C[1] + k[1] * C[2]**2, k[0] * C[0] * C[1] - 2 * k[1] * C[2]**2]
    return solve_ivp(f, (0, 10), [1, 1, 0], t_eval=te, rtol=1e-10, atol=1e-12).y


def rk4_block(s, col0, kk1, kk2, h, n, label):
    """RK4 for A + B -> C, 2C -> B + D (CA, CB, CC) from t = 0 with step h: 13 columns starting at col0"""
    from openpyxl.utils import get_column_letter as L
    c = [L(col0 + j) for j in range(4)]                 # t, CA, CB, CC
    s.ws.cell(s.r, col0, label).font = fB
    s.header(['t', 'CA', 'CB', 'CC'], col=col0, row=s.r + 1)
    r0 = s.r + 2

    def f(a, b_, cc):
        return ['(-{k1}*{a}*{b})'.format(k1=kk1, a=a, b=b_), '(-{k1}*{a}*{b}+{k2}*{c}^2)'.format(k1=kk1, k2=kk2, a=a, b=b_, c=cc),
                '({k1}*{a}*{b}-2*{k2}*{c}^2)'.format(k1=kk1, k2=kk2, a=a, b=b_, c=cc)]
    for i in range(n + 1):
        r = r0 + i
        if i == 0:
            vals = [0, 1, 1, 0]
        else:
            p = r - 1; A, B_, C_ = ['%s%d' % (c[j], p) for j in (1, 2, 3)]
            k1_ = f(A, B_, C_)
            s2 = ['(%s+%s/2*%s)' % (x, h, d) for x, d in zip((A, B_, C_), k1_)]; k2_ = f(*s2)
            s3 = ['(%s+%s/2*%s)' % (x, h, d) for x, d in zip((A, B_, C_), k2_)]; k3_ = f(*s3)
            s4 = ['(%s+%s*%s)' % (x, h, d) for x, d in zip((A, B_, C_), k3_)]; k4_ = f(*s4)
            vals = ['=%s%d+%s' % (c[0], p, h)] + ['=%s+%s/6*(%s+2*%s+2*%s+%s)' % (x, h, a, b_, cc, d) for x, a, b_, cc, d in zip((A, B_, C_), k1_, k2_, k3_, k4_)]
        for j, v_ in enumerate(vals):
            cell = s.ws.cell(r, col0 + j, v_); cell.number_format = '0.00000'; cell.font = fN
    s.r = r0 + n + 1
    return r0, c


for name_, Tn in (('ex_4_20', None),):
    b = Book(CH, 'ex_4_20', 'Example 4.20 - Kinetic constants from a non-linear fit of the batch data', 'A + B -> C (r1 = k1 CA CB), 2 C -> B + D (r2 = k2 CC²) at 300 and 330 K',
             [('300 K, 330 K', 'model Eqs. (4.44) integrated with RK4 (step 0.05 min) in the sheet; Solver: minimize the sum of squares changing k1, k2 (yellow)'),
              ('', 'confidence intervals: sensitivities ∂C/∂k by finite differences (two more RK4 tables with k1 and k2 increased by 0.1%), cov = s² (JᵀJ)⁻¹')])
    for T, Cd in DATA.items():
        Cd = np.array(Cd)
        fit = least_squares(lambda k: (model(k) - Cd)[:, 1:].ravel(), [0.5, 1.0], method='lm')
        J = fit.jac; s2 = 2 * fit.cost / (J.shape[0] - 2); hw = 2.06 * np.sqrt(np.diag(s2 * np.linalg.inv(J.T @ J)))
        sh = '%d K' % T; tag = 'T%d' % T
        s = b.sheet(sh, 'Example 4.20 - %d K' % T, 'Solver: minimize SS (B7) by changing B4:B5.')
        pos = s.rows([('k1', round(fit.x[0], 9), 'L/(mol min)', 'Solver variable', 'k1_' + tag, 'goal'), ('k2', round(fit.x[1], 9), 'L/(mol min)', 'Solver variable', 'k2_' + tag, 'goal'),
                      ('h (RK4 step)', 0.05, 'min', '', 'h_' + tag, 'in'), ('SS', 0, '(mol/L)²', 'objective', 'SS_' + tag, 'res', '0.000000'),
                      ('relative increment for the sensitivities', 0.001, '-', '', 'dk_' + tag, 'in')], fmt='0.0000')
        b.solver_model(s.ws, s.ref(pos['SS_' + tag]), "'%s'!$B$%d:$B$%d" % (sh, pos['k1_' + tag], pos['k2_' + tag]),
                       cons=[("'%s'!$B$%d" % (sh, pos['k1_' + tag]), 3, 0), ("'%s'!$B$%d" % (sh, pos['k2_' + tag]), 3, 0)])
        s.r += 1
        top = s.r
        # data and model at the data times
        r0, r1 = data_table(s, ['t (min)', 'CA', 'CB', 'CC', 'CA model', 'CB model', 'CC model'], [list(tdat), list(Cd[0]), list(Cd[1]), list(Cd[2])], fmt='0.0000',
                            extra=[(lambda i, r, r0, r1, j=j: '=INDEX(%s,ROUND(A%d/h_%s,0)+1)' % ('XX%d' % j, r, tag)) for j in range(3)])
        s.ws.cell(pos['SS_' + tag], 2).value = '=SUMXMY2(B{a}:D{b},E{a}:G{b})'.format(a=r0 + 1, b=r1)
        # sensitivities at the data times (rows r0+1..r1), 6 columns
        s.header(['∂CA/∂k1', '∂CB/∂k1', '∂CC/∂k1', '∂CA/∂k2', '∂CB/∂k2', '∂CC/∂k2'], col=9, row=r0 - 1)
        rr = r1 + 2
        s.r = rr
        n = 200
        ra, ca = rk4_block(s, 16, 'k1_' + tag, 'k2_' + tag, 'h_' + tag, n, 'RK4 with k1, k2')
        s.r = rr; rb, cb = rk4_block(s, 21, 'k1_%s*(1+dk_%s)' % (tag, tag), 'k2_' + tag, 'h_' + tag, n, 'k1 increased')
        s.r = rr; rc, cc_ = rk4_block(s, 26, 'k1_' + tag, 'k2_%s*(1+dk_%s)' % (tag, tag), 'h_' + tag, n, 'k2 increased')
        # replace the placeholder XX ranges
        for i in range(r0, r1 + 1):
            for j in range(3):
                cell = s.ws.cell(i, 5 + j); cell.value = cell.value.replace('XX%d' % j, '%s%d:%s%d' % (ca[j + 1], ra, ca[j + 1], ra + n))
            for j in range(3):
                for q, (rx, cx, kn) in enumerate(((rb, cb, 'k1'), (rc, cc_, 'k2'))):
                    cell = s.ws.cell(i, 9 + j + 3 * q,
                                     '=(INDEX({c}{r}:{c}{e},ROUND(A{i}/h_{t},0)+1)-{m}{i})/({k}_{t}*dk_{t})'.format(
                                         c=cx[j + 1], r=rx, e=rx + n, i=i, t=tag, m='EFG'[j], k=kn))
                    cell.number_format = '0.0000'; cell.font = fN
        # J^T J over the data points t > 0 (27 residuals)
        a1 = 'I%d:K%d' % (r0 + 1, r1); a2 = 'L%d:N%d' % (r0 + 1, r1)
        s.r = r1 + 2 + n + 4
        s.rows([('N − p', 3 * (len(tdat) - 1) - 2, '-', '27 residuals, 2 parameters', 'dof_' + tag, 'in'),
                ('s² = SS/(N − p)', '=SS_%s/dof_%s' % (tag, tag), '', '', 's2_' + tag, 'calc', '0.000E+00'),
                ('Σ J1²', '=SUMSQ(%s)' % a1, '', 'JᵀJ', 'J11_' + tag, 'calc'), ('Σ J1 J2', '=SUMPRODUCT(%s,%s)' % (a1, a2), '', '', 'J12_' + tag, 'calc'),
                ('Σ J2²', '=SUMSQ(%s)' % a2, '', '', 'J22_' + tag, 'calc'), ('det', '=J11_{0}*J22_{0}-J12_{0}^2'.format(tag), '', '', 'det_' + tag, 'calc'),
                ('t (95%)', '=TINV(0.05,dof_%s)' % tag, '', '', 'tq_' + tag, 'calc'),
                ('95% half-width k1', '=tq_{0}*SQRT(s2_{0}*J22_{0}/det_{0})'.format(tag), 'L/(mol min)', '', 'hw1_' + tag, 'res'),
                ('95% half-width k2', '=tq_{0}*SQRT(s2_{0}*J11_{0}/det_{0})'.format(tag), 'L/(mol min)', '', 'hw2_' + tag, 'res')], fmt='0.0000')
        s.chart(1, [2, 3, 4], r0, r1, 'I%d' % (top + 14), 'Data (%d K)' % T, 't (min)', 'C (mol/L)', names=['A', 'B', 'C'], marker=True, w=12, h=7)
        b.check('SS_' + tag, 2 * fit.cost, 2e-3); b.check('hw1_' + tag, hw[0], 3e-2); b.check('hw2_' + tag, hw[1], 3e-2)
    b.save()

# ---------------- Example 4.21: activation energy, two-step and one-step
T5 = [310, 320, 330, 340, 350.]; t9 = [0, 2, 5, 10, 15, 20, 30, 45, 60.]
C5 = [[1, .981, .970, .939, .872, .898, .774, .707, .634], [1, .971, .936, .834, .772, .689, .577, .390, .349],
      [1, .902, .752, .592, .446, .354, .205, .070, .057], [1, .757, .532, .296, .176, .034, .049, .006, .007],
      [1, .550, .224, .057, .010, .027, .000, .000, .004]]
Tr = 330.0
res = lambda p: (np.exp(-np.outer(p[0] * np.exp(-p[1] / 8.314 * (1 / np.array(T5) - 1 / Tr)), t9[1:])) - np.array(C5)[:, 1:]).ravel()
fit = least_squares(res, [0.05, 8e4], x_scale=[0.01, 1e4], method='lm')
J = fit.jac; s2 = 2 * fit.cost / (J.size // 2 - 2); se = np.sqrt(np.diag(s2 * np.linalg.inv(J.T @ J)))
b = Book(CH, 'ex_4_21', 'Example 4.21 - Activation energy: two-step and one-step methods', 'First-order runs at five temperatures',
         [('Two-step', 'k of each run (points with CA > 0.05) through the origin, then LINEST of ln k on 1/T'),
          ('One-step', 'CA = exp(−k(T) t), k(T) = kref exp(−Ea/R (1/T − 1/Tref)) fitted to all the data with Solver; standard errors from the analytic Jacobian')])
s = b.sheet('Two-step', 'Example 4.21 - two-step method', '')
lab = ['t (min)'] + ['CA, %d K' % T for T in T5] + ['t used, %d K' % T for T in T5] + ['G, %d K' % T for T in T5]
ext = [(lambda i, r, r0, r1, L=L: '=IF(%s%d>0.05,A%d,"")' % (L, r, r)) for L in 'BCDEF'] + [(lambda i, r, r0, r1, L=L: '=IF(%s%d>0.05,-LN(%s%d),"")' % (L, r, L, r)) for L in 'BCDEF']
r0, r1 = data_table(s, lab, [t9] + C5, fmt='0.0000', extra=ext)
s.header(['T (K)', 'k (1/min)', '1/T', 'ln k'], row=s.r); rk = s.r + 1
for j in range(5):
    tc, gc = 'GHIJK'[j], 'LMNOP'[j]
    s.ws.cell(rk + j, 1, T5[j]).font = fBlue
    s.ws.cell(rk + j, 2, '=SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s)' % (rng(tc, r0, r1), rng(gc, r0, r1), rng(tc, r0, r1), rng(tc, r0, r1))).number_format = '0.00000'
    s.ws.cell(rk + j, 3, '=1/A%d' % (rk + j)).number_format = '0.000000'; s.ws.cell(rk + j, 4, '=LN(B%d)' % (rk + j)).number_format = '0.0000'
s.r = rk + 6
Y, X = 'D%d:D%d' % (rk, rk + 4), 'C%d:C%d' % (rk, rk + 4)
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('slope = −Ea/R', linest(Y, X, 1, 1), 'K', '', 'slope', 'calc'),
        ('Ea, two-step', '=-slope*R_gas', 'J/mol', '', 'Ea2', 'res', '0')], fmt='0.00')
k2s = []
for c in C5:
    c = np.array(c); ok = c > 0.05; k2s.append((np.array(t9)[ok] @ -np.log(c[ok])) / (np.array(t9)[ok] @ np.array(t9)[ok]))
b.check('Ea2', -np.polyfit(1 / np.array(T5), np.log(k2s), 1)[0] * 8.314); b.check("'Two-step'!B%d" % rk, k2s[0])
s = b.sheet('One-step', 'Example 4.21 - one-step method', 'Solver: minimize SS changing kref and Ea (yellow).')
pos = s.rows([('Tref', Tr, 'K', '', 'Tref', 'in'), ('kref', round(fit.x[0], 10), '1/min', 'Solver variable', 'kref', 'goal'),
              ('Ea', round(fit.x[1], 4), 'J/mol', 'Solver variable', 'Ea1', 'goal'), ('SS', 0, '(mol/L)²', 'objective', 'SS1', 'res', '0.000000')], fmt='0.0000')
s.r += 1
# one row per data point (T, t, C): 40 points with t > 0
pts = [(T, t, C5[i][j]) for i, T in enumerate(T5) for j, t in enumerate(t9) if j > 0]
r0, r1 = data_table(s, ['T (K)', 't (min)', 'CA', 'k(T)', 'CA model', '∂C/∂kref', '∂C/∂Ea'], [[p[0] for p in pts], [p[1] for p in pts], [p[2] for p in pts]], fmt='0.00000', extra=[
    g('=kref*EXP(-Ea1/R_gas*(1/A{r}-1/Tref))'), g('=EXP(-D{r}*B{r})'), g('=-E{r}*B{r}*D{r}/kref'), g('=E{r}*B{r}*D{r}*(1/A{r}-1/Tref)/R_gas')])
s.ws.cell(pos['SS1'], 2).value = '=SUMXMY2(%s,%s)' % (rng('C', r0, r1), rng('E', r0, r1))
b.solver_model(s.ws, s.ref(pos['SS1']), "'One-step'!$B$%d:$B$%d" % (pos['kref'], pos['Ea1']))
a1, a2 = rng('F', r0, r1), rng('G', r0, r1)
s.rows([('s² = SS/(N − 2)', '=SS1/(%d-2)' % len(pts), '', '', 's2o', 'calc', '0.000E+00'), ('Σ J1²', '=SUMSQ(%s)' % a1, '', '', 'Jk', 'calc', '0.000E+00'),
        ('Σ J1 J2', '=SUMPRODUCT(%s,%s)' % (a1, a2), '', '', 'Jke', 'calc', '0.000E+00'), ('Σ J2²', '=SUMSQ(%s)' % a2, '', '', 'Je', 'calc', '0.000E+00'),
        ('t (95%)', '=TINV(0.05,%d)' % (len(pts) - 2), '', '', 'tqo', 'calc'),
        ('95% half-width of Ea', '=tqo*SQRT(s2o*Jk/(Jk*Je-Jke^2))', 'J/mol', '', 'hwE', 'res', '0')], fmt='0.0000')
from scipy.stats import t as student
b.check('SS1', 2 * fit.cost, 2e-3); b.check('hwE', student.ppf(0.975, J.shape[0] - 2) * se[1], 2e-2); b.save()

# ---------------- Example 4.22
b = Book(CH, 'ex_4_22', 'Example 4.22 - Arrhenius parameters from two temperatures, with uncertainty', 'k1, k2 of Example 4.20 at 300 and 330 K; Eq. (4.46)')
s = b.sheet('Solution', 'Example 4.22', 'Ea = R ln(k(T2)/k(T1))/(1/T1 − 1/T2); half-width from the propagation of the relative half-widths.')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('T1', 300, 'K', '', 'Ta', 'in'), ('T2', 330, 'K', '', 'Tb', 'in')])
r0, r1 = s.table(['reaction', 'k(T1)', 'k(T2)', 'hw(T1)', 'hw(T2)', 'Ea (J/mol)', 'hw Ea (J/mol)', 'k0 (L/(mol min))'], 2, [
    lambda i, r: ['R1', 'R2'][i], lambda i, r: [0.483, 0.959][i], lambda i, r: [0.952, 2.90][i], lambda i, r: [0.005, 0.025][i], lambda i, r: [0.012, 0.11][i],
    lambda i, r: '=R_gas*LN(C%d/B%d)/(1/Ta-1/Tb)' % (r, r), lambda i, r: '=R_gas/(1/Ta-1/Tb)*SQRT((D%d/B%d)^2+(E%d/C%d)^2)' % (r, r, r, r),
    lambda i, r: '=B%d*EXP(F%d/(R_gas*Ta))' % (r, r)], fmt=['General', '0.000', '0.000', '0.000', '0.000', '0', '0', '0.000E+00'])
for r in range(r0, r1 + 1):
    for c in range(2, 6): s.ws.cell(r, c).font = fBlue
    s.ws.cell(r, 6).fill = RES; s.ws.cell(r, 7).fill = RES
d = 1 / 300 - 1 / 330
b.check("'Solution'!F%d" % r0, 8.314 * np.log(0.952 / 0.483) / d); b.check("'Solution'!G%d" % r1, 8.314 / d * np.hypot(0.025 / 0.959, 0.11 / 2.90)); b.save()
print('chapter 4 (b) done')
