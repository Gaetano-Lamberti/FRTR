"""Excel workbooks of the problems of Chapter 4 (4.1-4.12)."""
from ch04_tools import *
import numpy as np
from scipy.optimize import least_squares

CH = 'ch04'
g = lambda f: (lambda i, r, r0, r1: f.format(r=r, r0=r0))


def reg0_rows(x, y, name, unit, note=''):
    return [('k', origin(x, y), unit, note, 'k_' + name, 'res'),
            ('standard error', '=SQRT(SUMPRODUCT((%s-k_%s*%s)^2)/(COUNT(%s)-1)/SUMSQ(%s))' % (y, name, x, x, x), unit, '', 'se_' + name, 'calc'),
            ('R²', r2_origin(x, y, 'k_' + name), '-', '', 'R2_' + name, 'calc')]


# ---------------- Problem 4.1
b = Book(CH, 'pr_4_1', 'Problem 4.1 - A -> 2 R at constant pressure from the volume', '500 K, 0.5 bar of A in an equimolar mixture with inert (εA = 0.5)')
s = b.sheet('Solution', 'Problem 4.1', 'XA = 2 ξ (per mol of initial mixture), ξ = V/V0 − 1; G1 = −ln(1 − XA), G2 from Eq. (4.32) with εA = 0.5.')
s.rows([('pA0', 0.5e5, 'Pa', '', 'pA0', 'in'), ('T', 500, 'K', '', 'T_', 'in'), ('εA', 0.5, '-', '', 'eps', 'in'), ('CA0', '=pA0/(8.314*T_)', 'mol/m3', '', 'C0', 'calc')], fmt='0.000')
r0, r1 = data_table(s, ['t (min)', 'V/V0', 'ξ', 'XA', 'G1', 'G2'], [[0.0, 5.0, 10.0, 20.0, 30.0, 45.0, 60.0], [1.0, 1.11, 1.195, 1.316, 1.39, 1.447, 1.476]], fmt='0.0000',
                    extra=[g('=B{r}-1'), g('=2*C{r}'), g('=-LN(1-D{r})'), g('=((1+eps)*D{r}/(1-D{r})+eps*LN(1-D{r}))/C0')])
x = rng('A', r0 + 1, r1)
s.rows(reg0_rows(x, rng('E', r0 + 1, r1), '1', '1/min', 'first order') + reg0_rows(x, rng('F', r0 + 1, r1), '2', 'm3/(mol min)', 'second order'), fmt='0.00000')
s.chart(1, [5], r0, r1, 'H4', 'Figure A4.2 (a): first order', 't (min)', '−ln(1 − XA)', marker=True, w=12, h=7)
b.check('k_1', 0.05032483); b.check('R2_1', 0.99984946); b.check('k_2', 0.02829909); b.check('se_1', 0.00015613, 3e-3); b.save()

# ---------------- Problem 4.2
b = Book(CH, 'pr_4_2', 'Problem 4.2 - 2 A -> R at constant volume from the pressure', '600 K, pure A at 2 bar')
s = b.sheet('Solution', 'Problem 4.2', 'ξ/V = (p0 − p)/(RT) (ν̄ = −1), CA = CA0 − 2 ξ/V; second order: G = (1/CA − 1/CA0)/2.')
s.rows([('T', 600, 'K', '', 'T_', 'in'), ('p0', 2e5, 'Pa', '', 'p0', 'in'), ('CA0', '=p0/(8.314*T_)', 'mol/m3', '', 'C0', 'calc')], fmt='0.000')
r0, r1 = data_table(s, ['t (min)', 'p (bar)', 'ξ/V', 'CA', 'G2', 'G1'], [[0, 5, 10, 20, 30, 45, 60], [2.0, 1.834, 1.715, 1.553, 1.455, 1.357, 1.292]], fmt='0.00000',
                    extra=[g('=(p0-B{r}*1E5)/(8.314*T_)'), g('=C0-2*C{r}'), g('=0.5*(1/D{r}-1/C0)'), g('=LN(C0/D{r})')])
x = rng('A', r0 + 1, r1)
s.rows(reg0_rows(x, rng('E', r0 + 1, r1), '2', 'm3/(mol min)', 'second order') + reg0_rows(x, rng('F', r0 + 1, r1), '1', '1/min', 'first order') +
       [('k2', '=k_2/60', 'm3/(mol s)', '', 'k2s', 'res', '0.000E+00'), ('XA at 60 min', '=1-D%d/C0' % r1, '-', '', 'Xend', 'res')], fmt='0.000000')
b.check('k_2', 0.00050169); b.check('R2_1', 0.92099578); b.check('Xend', 0.708, 2e-3); b.save()

# ---------------- Problem 4.3
b = Book(CH, 'pr_4_3', 'Problem 4.3 - Order from the half-lives', 't½ ∝ CA0^(1−n): ln t½ against ln CA0')
s = b.sheet('Solution', 'Problem 4.3', 'n = 1 − slope; for n = 3/2: k = (√2 − 1)/(0.5 t½ CA0^0.5).')
r0, r1 = data_table(s, ['CA0 (mol/L)', 't½ (min)', 'ln CA0', 'ln t½', 'k (n = 3/2)'], [[0.25, 0.5, 1, 2.], [64, 45, 32, 23.]], fmt='0.0000',
                    extra=[g('=LN(A{r})'), g('=LN(B{r})'), g('=(SQRT(2)-1)/(0.5*B{r}*A{r}^0.5)')])
Y, X = rng('D', r0, r1), rng('C', r0, r1)
s.rows([('slope', linest(Y, X, 1, 1), '-', '', 'slope', 'res'), ('95% half-width', '=TINV(0.05,2)*' + linest(Y, X, 2, 1)[1:], '-', '', 'ci', 'res'),
        ('n = 1 − slope', '=1-slope', '-', '', 'n_', 'res'), ('mean k', '=AVERAGE(%s)' % rng('E', r0, r1), '(L/mol)^0.5/min', '', 'kmean', 'res')], fmt='0.0000')
b.check('slope', -0.49211672); b.check('ci', 0.02157348, 2e-3); b.check('kmean', 0.02582016); b.save()

# ---------------- Problem 4.4
b = Book(CH, 'pr_4_4', 'Problem 4.4 - Orders from initial rates', 'r0 = k CA0^α CB0^β, six runs: LINEST of ln r0 on ln CA0 and ln CB0')
s = b.sheet('Solution', 'Problem 4.4', '')
r0, r1 = data_table(s, ['CA0', 'CB0', 'r0', 'ln CA0', 'ln CB0', 'ln r0', 'ln r0 − ln CA0 − 0.5 ln CB0'],
                    [[0.5, 1, 2, 1, 1, 2], [0.5, .5, .5, 1, 2, 2], [0.014, 0.0282, 0.0554, 0.0388, 0.0566, 0.1149]], fmt='0.0000',
                    extra=[g('=LN(A{r})'), g('=LN(B{r})'), g('=LN(C{r})'), g('=F{r}-D{r}-0.5*E{r}')])
Y, X = rng('F', r0, r1), 'D%d:E%d' % (r0, r1)
s.rows([('α', linest(Y, X, 1, 2), '-', '', 'alpha_', 'res'), ('β', linest(Y, X, 1, 1), '-', '', 'beta_', 'res'), ('ln k', linest(Y, X, 1, 3), '', '', 'lnk', 'calc'),
        ('k', '=EXP(lnk)', '', '', 'k_', 'res'), ('t (95%, 3 dof)', '=TINV(0.05,3)', '', '', 'tq', 'calc'),
        ('95% hw α', '=tq*' + linest(Y, X, 2, 2)[1:], '-', '', 'ci_a', 'res'), ('95% hw β', '=tq*' + linest(Y, X, 2, 1)[1:], '-', '', 'ci_b', 'res'),
        ('k with α = 1, β = 1/2', '=EXP(AVERAGE(%s))' % rng('G', r0, r1), '', '', 'kfix', 'res')], fmt='0.0000')
b.check('alpha_', 1.0014928); b.check('beta_', 0.5121493); b.check('ci_b', 0.0393089, 2e-3); b.check('kfix', 0.03967863); b.save()

# ---------------- Problem 4.5
b = Book(CH, 'pr_4_5', 'Problem 4.5 - Reversible first-order reaction from the equilibrium approach', 'A = R, ξe/V = 0.7 mol/L (CA,e = 0.3)')
s = b.sheet('Solution', 'Problem 4.5', 'f = ξ/ξe; −ln(1 − f) = (kf + kb) t with the points f < 0.95.')
s.rows([('ξe/V', 0.7, 'mol/L', '', 'xe', 'in')], fmt='0.000')
r0, r1 = data_table(s, ['t (min)', 'CA', 'f = ξ/ξe', 't used', 'G used'], [[0.0, 2.0, 5.0, 10.0, 15.0, 20.0, 30.0, 45.0, 60.0], [1.0, 0.872, 0.727, 0.556, 0.453, 0.39, 0.332, 0.312, 0.3]],
                    fmt='0.0000', extra=[g('=(1-B{r})/xe'), g('=IF(C{r}<0.95,A{r},"")'), g('=IF(C{r}<0.95,-LN(1-C{r}),"")')])
s.rows([('kf + kb', '=SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s)' % (rng('D', r0, r1), rng('E', r0, r1), rng('D', r0, r1), rng('D', r0, r1)), '1/min', '', 'ks', 'res'),
        ('KC = 0.7/0.3', '=xe/(1-xe)', '-', '', 'Kc', 'calc'), ('kf', '=ks*Kc/(1+Kc)', '1/min', '', 'kf', 'res'), ('kb', '=ks/(1+Kc)', '1/min', '', 'kb', 'res')], fmt='0.00000')
b.check('ks', 0.10181624); b.check('kf', 0.07127137); b.save()

# ---------------- Problems 4.6, 4.7
b = Book(CH, 'pr_4_6', 'Problem 4.6 - Series reactions from the time of the maximum', 'A -> R -> S: k1 from CA (75% conversion in 5 min), k2 = k1/2')
s = b.sheet('Solution', 'Problem 4.6', '')
s.rows([('time for CA/CA0 = 1/4', 5, 'min', '', 't4', 'in'), ('k1 = ln 4/t', '=LN(4)/t4', '1/min', '', 'k1p', 'res'), ('k2 = k1/2', '=k1p/2', '1/min', '', 'k2p', 'res')], fmt='0.0000')
b.check('k1p', np.log(4) / 5); b.save()
b = Book(CH, 'pr_4_7', 'Problem 4.7 - Parallel reactions from the half-life and the product ratio', 'A -> R, A -> S: t½ = 10 min, CR/CS = 3')
s = b.sheet('Solution', 'Problem 4.7', '')
s.rows([('t½', 10, 'min', '', 'th', 'in'), ('CR/CS', 3, '-', '= k1/k2', 'q', 'in'), ('k1 + k2 = ln 2/t½', '=LN(2)/th', '1/min', '', 's_', 'calc'),
        ('k1', '=s_*q/(1+q)', '1/min', '', 'k1p', 'res'), ('k2', '=s_/(1+q)', '1/min', '', 'k2p', 'res')], fmt='0.0000')
b.check('k1p', 0.75 * np.log(2) / 10); b.save()

# ---------------- Problem 4.8
b = Book(CH, 'pr_4_8', 'Problem 4.8 - Arrhenius parameters and their correlation', 'k at four temperatures; regression on 1/T and on 1/T − 1/Tref (Tref = 315 K)')
s = b.sheet('Solution', 'Problem 4.8', 'Correlation of the estimates: cov(a, b)/(se_a se_b), with cov from (XᵀX)⁻¹ s².')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('Tref', 315, 'K', '', 'Tref', 'in')])
r0, r1 = data_table(s, ['T (K)', 'k (1/s)', '1/T', 'ln k', '1/T − 1/Tref'], [[300, 310, 320, 330.], [0.000226, 0.00063, 0.00155, 0.00362]], fmt='0.000000',
                    extra=[g('=1/A{r}'), g('=LN(B{r})'), g('=1/A{r}-1/Tref')])
Y, X, X2 = rng('D', r0, r1), rng('C', r0, r1), rng('E', r0, r1)
s.rows([('slope', linest(Y, X, 1, 1), 'K', '', 'b1', 'calc', '0.0'), ('intercept ln k0', linest(Y, X, 1, 2), '', '', 'b0', 'res', '0.000'),
        ('t (95%, 2 dof)', '=TINV(0.05,2)', '', '', 'tq', 'calc', '0.000'),
        ('Ea', '=-b1*R_gas', 'J/mol', '', 'Ea', 'res', '0'), ('95% hw Ea', '=tq*' + linest(Y, X, 2, 1)[1:] + '*R_gas', 'J/mol', '', 'ciEa', 'res', '0'),
        ('k0', '=EXP(b0)', '1/s', '', 'k0', 'res', '0.000E+00'), ('k0 factor (95%)', '=EXP(tq*' + linest(Y, X, 2, 2)[1:] + ')', '-', 'k0 within k0/f and k0 f', 'k0f', 'res', '0.00'),
        ('correlation ln k0 - Ea', '=-AVERAGE(%s)/SQRT(AVERAGE(%s)^2+VARP(%s))' % (X, X, X), '-', '= −x̄/√(mean of x²)', 'corr', 'res', '0.0000'),
        ('kref = k(Tref)', '=EXP(' + linest(Y, X2, 1, 2)[1:] + ')', '1/s', 'intercept with x = 1/T − 1/Tref', 'kref', 'res', '0.000E+00'),
        ('kref factor (95%)', '=EXP(tq*' + linest(Y, X2, 2, 2)[1:] + ')', '-', 'much narrower', 'kreff', 'res', '0.0000'),
        ('correlation, centred', '=-AVERAGE(%s)/SQRT(AVERAGE(%s)^2+VARP(%s))' % (X2, X2, X2), '-', 'almost uncorrelated', 'corrr', 'res', '0.0000')], fmt='0.0000')
b.check('Ea', 75946.727); b.check('ciEa', 3746.893, 2e-3); b.check('corr', -0.99936919); b.check('kreff', 1.05225765); b.check('corrr', -0.03545652, 2e-3); b.save()

# ---------------- Problem 4.9
b = Book(CH, 'pr_4_9', 'Problem 4.9 - Rate of an autocatalytic reaction', 'r = k CA (C0 − CA), k = 0.5 L/(mol min), C0 = CA0 + CR0 = 1.01 mol/L (Figure A4.7)')
s = b.sheet('Solution', 'Problem 4.9', 'The rate is maximum at CA = C0/2.')
s.rows([('k', 0.5, 'L/(mol min)', '', 'k_', 'in'), ('C0', 1.01, 'mol/L', '', 'C0', 'in'), ('CA at the maximum', '=C0/2', 'mol/L', '', 'CAm', 'res'),
        ('maximum rate', '=k_*CAm*(C0-CAm)', 'mol/(L min)', '', 'rm', 'res')], fmt='0.0000')
r0, r1 = s.table(['CA (mol/L)', 'r (mol/(L min))'], 21, [lambda i, r: round(0.05 * i, 2), lambda i, r: '=k_*A%d*(C0-A%d)' % (r, r)], fmt='0.0000')
s.chart(1, [2], r0, r1, 'F4', 'Figure A4.7', 'CA (mol/L)', 'r', w=12, h=7)
b.check('rm', 0.5 * 0.505**2); b.save()

# ---------------- Problem 4.10
b = Book(CH, 'pr_4_10', 'Problem 4.10 - Catalyzed path from k_obs', 'k_obs = k1 + k2 C_cat: LINEST with confidence intervals')
s = b.sheet('Solution', 'Problem 4.10', '')
r0, r1 = data_table(s, ['C_cat', 'k_obs'], [[0, 1, 2, 3.], [0.012, 0.0297, 0.0477, 0.064]], fmt='0.0000')
Y, X = rng('B', r0, r1), rng('A', r0, r1)
s.rows([('k1 (intercept)', linest(Y, X, 1, 2), '', '', 'k1i', 'res'), ('k2 (slope)', linest(Y, X, 1, 1), '', '', 'k2s', 'res'),
        ('95% hw k1', '=TINV(0.05,2)*' + linest(Y, X, 2, 2)[1:], '', '', 'ci1', 'res'), ('95% hw k2', '=TINV(0.05,2)*' + linest(Y, X, 2, 1)[1:], '', '', 'ci2', 'res'),
        ('R²', linest(Y, X, 3, 1), '-', '', 'R2', 'calc')], fmt='0.000000')
b.check('k1i', 0.01225); b.check('k2s', 0.0174); b.check('ci1', 0.00211444, 2e-3); b.save()

# ---------------- Problem 4.11
T5 = [310, 320, 330, 340, 350.]; t9 = [0, 2, 5, 10, 15, 20, 30, 45, 60.]
C5 = [[1, .981, .970, .939, .872, .898, .774, .707, .634], [1, .971, .936, .834, .772, .689, .577, .390, .349],
      [1, .902, .752, .592, .446, .354, .205, .070, .057], [1, .757, .532, .296, .176, .034, .049, .006, .007],
      [1, .550, .224, .057, .010, .027, .000, .000, .004]]
b = Book(CH, 'pr_4_11', 'Problem 4.11 - Weighted two-step method', 'Rate constants of Example 4.21 with their standard errors; weights w = (k/se_k)²')
s = b.sheet('Solution', 'Problem 4.11', 'Weighted least squares of ln k on 1/T: normal equations written out (sums with the weights).')
lab = ['t (min)'] + ['CA, %d K' % T for T in T5] + ['t used, %d K' % T for T in T5] + ['G, %d K' % T for T in T5]
ext = [(lambda i, r, r0, r1, L=L: '=IF(AND(%s%d>0.05,A%d>0),A%d,"")' % (L, r, r, r)) for L in 'BCDEF'] + \
      [(lambda i, r, r0, r1, L=L: '=IF(AND(%s%d>0.05,A%d>0),-LN(%s%d),"")' % (L, r, r, L, r)) for L in 'BCDEF']
r0, r1 = data_table(s, lab, [t9] + C5, fmt='0.0000', extra=ext)
s.header(['T (K)', 'k', 'se_k', 'se_k/k (%)', 'w = (k/se)²', 'x = 1/T', 'y = ln k', 'w x', 'w y', 'w x²', 'w x y'], row=s.r); rk = s.r + 1
for j in range(5):
    tc, gc = 'GHIJK'[j], 'LMNOP'[j]; r = rk + j; T_, G_ = rng(tc, r0, r1), rng(gc, r0, r1)
    vals = [T5[j], '=SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s)' % (T_, G_, T_, T_),
            '=SQRT((SUMSQ({G})-2*B{r}*SUMPRODUCT({T},{G})+B{r}^2*SUMSQ({T}))/(COUNT({T})-1)/SUMSQ({T}))'.format(G=G_, T=T_, r=r),
            '=C%d/B%d*100' % (r, r), '=(B%d/C%d)^2' % (r, r), '=1/A%d' % r, '=LN(B%d)' % r, '=E%d*F%d' % (r, r), '=E%d*G%d' % (r, r), '=E%d*F%d^2' % (r, r), '=E%d*F%d*G%d' % (r, r, r)]
    for c, v in enumerate(vals):
        cc = s.ws.cell(r, 1 + c, v); cc.number_format = '0.00000' if c != 4 else '0'; cc.font = fN
s.r = rk + 6
S = lambda c: 'SUM(%s%d:%s%d)' % (c, rk, c, rk + 4)
s.rows([('Σw', '=' + S('E'), '', '', 'Sw', 'calc'), ('Σwx', '=' + S('H'), '', '', 'Swx', 'calc'), ('Σwy', '=' + S('I'), '', '', 'Swy', 'calc'),
        ('Σwx²', '=' + S('J'), '', '', 'Swxx', 'calc'), ('Σwxy', '=' + S('K'), '', '', 'Swxy', 'calc'), ('D = ΣwΣwx² − (Σwx)²', '=Sw*Swxx-Swx^2', '', '', 'Dw', 'calc'),
        ('slope', '=(Sw*Swxy-Swx*Swy)/Dw', 'K', '', 'slw', 'calc'), ('intercept', '=(Swxx*Swy-Swx*Swxy)/Dw', '', '', 'icw', 'calc'),
        ('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('Ea, weighted', '=-slw*R_gas', 'J/mol', '', 'Ea', 'res', '0'),
        ('χ² = Σ w (y − a − b x)²', '=SUMPRODUCT(E{0}:E{1},(G{0}:G{1}-icw-slw*F{0}:F{1})^2)'.format(rk, rk + 4), '', '3 dof', 'chi2', 'res', '0.00'),
        ('se Ea (a priori weights)', '=SQRT(Sw/Dw)*R_gas', 'J/mol', '', 'seA', 'res', '0'), ('se Ea (scaled by χ²/3)', '=SQRT(chi2/3*Sw/Dw)*R_gas', 'J/mol', '', 'seS', 'res', '0')], fmt='0.0000')
b.check('Ea', 83076.779); b.check('chi2', 12.2155783, 3e-3); b.check('seA', 671.35482, 3e-3); b.check('seS', 1354.7168, 3e-3); b.save()

# ---------------- Problem 4.12: one synthetic data set with random noise
b = Book(CH, 'pr_4_12', 'Problem 4.12 - Two-step and one-step methods on synthetic data', 'First-order runs at 310-350 K, kref = 0.050 1/min at 330 K, Ea = 85 kJ/mol, noise σ',
         [('Solution', 'one data set with normal noise (NORM.INV(RAND())): press F9 for a new set; the two-step Ea is updated at once, the one-step Ea needs Solver again'),
          ('', 'the distribution of the estimates (1000 data sets, Figure A4.8) is in the Python script pr_4_12.py: a Monte Carlo study is not practical in a spreadsheet')])
s = b.sheet('Solution', 'Problem 4.12', 'Solver: minimize SS changing kref and Ea (yellow) for the one-step method.')
pos = s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('Tref', 330, 'K', '', 'Tref', 'in'), ('kref (true)', 0.05, '1/min', '', 'krt', 'in'),
              ('Ea (true)', 85000, 'J/mol', '', 'Eat', 'in'), ('σ (noise)', 0.02, 'mol/L', '', 'sig', 'in'),
              ('kref, one-step', 0.05, '1/min', 'Solver variable', 'kref', 'goal'), ('Ea, one-step', 85000, 'J/mol', 'Solver variable', 'Ea1', 'goal'),
              ('SS', 0, '', 'Solver objective', 'SS1', 'res', '0.000000')], fmt='0.0000')
tt = [2, 5, 10, 15, 20, 30, 45, 60.]
pts = [(T, t) for T in T5 for t in tt]
r0, r1 = data_table(s, ['T (K)', 't (min)', 'k true', 'CA (synthetic)', 'CA one-step', 't used', 'G'], [[p[0] for p in pts], [p[1] for p in pts]], fmt='0.0000', extra=[
    g('=krt*EXP(-Eat/R_gas*(1/A{r}-1/Tref))'), g('=ROUND(MAX(0,EXP(-C{r}*B{r})+sig*NORMINV(RAND(),0,1)),3)'),
    g('=EXP(-kref*EXP(-Ea1/R_gas*(1/A{r}-1/Tref))*B{r})'), g('=IF(D{r}>0.05,B{r},"")'), g('=IF(D{r}>0.05,-LN(D{r}),"")')])
s.ws.cell(pos['SS1'], 2).value = '=SUMXMY2(%s,%s)' % (rng('D', r0, r1), rng('E', r0, r1))
b.solver_model(s.ws, s.ref(pos['SS1']), "'Solution'!$B$%d:$B$%d" % (pos['kref'], pos['Ea1']))
s.header(['T (K)', 'k two-step', '1/T', 'ln k'], row=s.r); rk = s.r + 1
for j in range(5):
    a_, z_ = r0 + 8 * j, r0 + 8 * j + 7
    s.ws.cell(rk + j, 1, T5[j])
    s.ws.cell(rk + j, 2, '=SUMPRODUCT(F{0}:F{1},G{0}:G{1})/SUMPRODUCT(F{0}:F{1},F{0}:F{1})'.format(a_, z_)).number_format = '0.00000'
    s.ws.cell(rk + j, 3, '=1/A%d' % (rk + j)); s.ws.cell(rk + j, 4, '=LN(B%d)' % (rk + j))
s.r = rk + 6
s.rows([('Ea, two-step', '=-R_gas*' + linest('D%d:D%d' % (rk, rk + 4), 'C%d:C%d' % (rk, rk + 4), 1, 1)[1:], 'J/mol', '', 'Ea2', 'res', '0')])
b.save()
print('chapter 4 problems done')
