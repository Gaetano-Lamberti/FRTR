"""Excel workbooks of Chapter 4, examples 4.1-4.12."""
from ch04_tools import *
import numpy as np

CH = 'ch04'
t10 = [0, .5, 1, 1.5, 2, 3, 4, 6, 8, 10]
CA10 = [1, .806, .663, .571, .493, .381, .287, .173, .107, .065]
CB10 = [1, .811, .711, .640, .598, .552, .530, .498, .480, .477]
CC10 = [0, .185, .258, .293, .292, .263, .231, .178, .140, .121]
tp = [0, 5, 10, 15, 20, 30, 40, 60]; pp = [8.00, 9.59, 11.03, 12.32, 13.49, 15.48, 17.09, 19.46]

# ---------------- Example 4.1
b = Book(CH, 'ex_4_1', 'Example 4.1 - Unmeasured concentrations from the reaction invariants',
         'A + B -> C (1), 2 C -> B + D (2); CA and CC measured, CB used as a check',
         [('Solution', 'Invariants from the balances: CA + CC + 2 CD and CB + CC + CD are constant (a^T ν = 0)')])
s = b.sheet('Solution', 'Example 4.1 - reaction invariants and the unmeasured species',
            'dCA/dt + dCC/dt + 2 dCD/dt = 0 and dCB/dt + dCC/dt + dCD/dt = 0: the rates cancel, whatever the rate laws.')
pn = matrix(s, [[-1, 0], [-1, 1], [1, -2], [0, 1]], ['A', 'B', 'C', 'D'], ['R1', 'R2'], 'Stoichiometric matrix ν')
s.rows([('det ν_m (rows A, C)', det_formula(pn, [0, 2], [0, 1]), '-', 'non-zero: A and C are enough', 'detm', 'res'),
        ('CA0', 1, 'mol/L', '', 'CA0', 'in'), ('CB0', 1, 'mol/L', '', 'CB0', 'in'), ('CC0', 0, 'mol/L', '', 'CC0', 'in'), ('CD0', 0, 'mol/L', '', 'CD0', 'in'),
        ('invariant CA + CC + 2 CD', '=CA0+CC0+2*CD0', 'mol/L', 'a = [1 0 1 2]', 'invACD', 'res'),
        ('invariant CB + CC + CD', '=CB0+CC0+CD0', 'mol/L', 'a = [0 1 1 1]', 'invBCD', 'res')])
r0, r1 = data_table(s, ['t (min)', 'CA meas.', 'CB meas.', 'CC meas.', 'ξ1/V', 'ξ2/V', 'CB calc.', 'CD calc.', 'CB calc. − meas.'], [t10, CA10, CB10, CC10], extra=[
    lambda i, r, *_: '=CA0-B%d' % r,                       # A only in R1
    lambda i, r, *_: '=H%d-CD0' % r,                       # D only in R2
    lambda i, r, *_: '=invBCD-D%d-H%d' % (r, r), lambda i, r, *_: '=(invACD-B%d-D%d)/2' % (r, r),
    lambda i, r, *_: '=G%d-C%d' % (r, r)])
s.rows([('max |CB calc. − CB meas.|', '=MAX(MAX(I%d:I%d),-MIN(I%d:I%d))' % (r0, r1, r0, r1), 'mol/L', 'the measurements are consistent', 'maxdev', 'res')], fmt='0.000')
b.check('maxdev', 0.008, 0.1); b.check("'Solution'!H%d" % r1, 0.407, 2e-3); b.check("'Solution'!E%d" % r1, 0.935); b.save()

# ---------------- Example 4.2
b = Book(CH, 'ex_4_2', 'Example 4.2 - Following a gas-phase decomposition by the total pressure', 'DTBP, A -> 2 R + S at 428 K and constant volume')
s = b.sheet('Solution', 'Example 4.2', 'ξ/V = (p − p0)/(ν̄ RT), Eq. (4.4); CA = CA0 + νA ξ/V; XA = −νA ξ/(V CA0).')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('T', 428, 'K', '', 'T_', 'in'), ('νA', -1, '-', '', 'nuA', 'in'), ('ν̄', 2, '-', '', 'nubar', 'in'),
        ('CA0 = p0/(RT)', '=B%d/(R_gas*T_)' % (s.r + 7), 'mol/m3', 'pure A at t = 0', 'CA0', 'res', '0.000')])
r0, r1 = data_table(s, ['t (min)', 'p (Pa)', 'ξ/V (mol/m3)', 'CA (mol/m3)', 'XA'], [tp, [x * 1e3 for x in pp]], fmt=['0', '0', '0.000', '0.000', '0.000'], extra=[
    lambda i, r, r0, r1: '=(B%d-B$%d)/(nubar*R_gas*T_)' % (r, r0), lambda i, r, *_: '=CA0+nuA*C%d' % r, lambda i, r, *_: '=-nuA*C%d/CA0' % r])
b.check("'Solution'!E%d" % r1, 0.716, 2e-3); b.check("'Solution'!D%d" % r1, 0.638, 2e-3); b.save()

# ---------------- Example 4.3
b = Book(CH, 'ex_4_3', 'Example 4.3 - Rates by finite differences', 'Data of Example 4.1; backward, forward and weighted centered differences, Eq. (4.8)')
s = b.sheet('Solution', 'Example 4.3', 'Centered difference = weighted mean of the backward and forward ones; k1 = −dCA/dt/(CA CB).')
r0, r1 = data_table(s, ['t (min)', 'CA', 'CB', 'backward', 'forward', 'centered', 'k1 = r/(CA CB)'], [t10, CA10, CB10], extra=[
    lambda i, r, r0, r1: '=-(B%d-B%d)/(A%d-A%d)' % (r, r - 1, r, r - 1) if r > r0 else '',
    lambda i, r, r0, r1: '=-(B%d-B%d)/(A%d-A%d)' % (r + 1, r, r + 1, r) if r < r1 else '',
    lambda i, r, r0, r1: ('=-(' + cd('A', 'B', r)[1:] + ')') if r0 < r < r1 else '',
    lambda i, r, r0, r1: '=F%d/(B%d*C%d)' % (r, r, r) if r0 < r < r1 else ''])
s.rows([('mean k1', '=AVERAGE(G%d:G%d)' % (r0 + 1, r1 - 1), 'L/(mol min)', '', 'k1m', 'res')], fmt='0.000')
s.chart(1, [4, 5, 6], r0, r1, 'I4', 'Rates of disappearance of A', 't (min)', '−dCA/dt (mol/(L min))', names=['backward', 'forward', 'centered'], marker=True)
b.check('k1m', 0.504, 2e-3); b.check("'Solution'!F%d" % (r0 + 1), 0.337, 2e-3); b.save()

# ---------------- Example 4.4
b = Book(CH, 'ex_4_4', 'Example 4.4 - Rates from a fitted curve', 'CA of Example 4.1: (a) polynomial of degree 4; (b) CA/CA0 = a exp(−b t) + (1 − a) exp(−c t)',
         [('Solution', '(a) LINEST on t, t², t³, t⁴; (b) Solver: minimize the sum of squares (yellow cells a, b, c)')])
s = b.sheet('Solution', 'Example 4.4', 'The derivative of the fitted function gives −rA at every point.')
P = np.polyfit(t10, CA10, 4)
from scipy.optimize import curve_fit
f = lambda t, a, b, c: a * np.exp(-b * t) + (1 - a) * np.exp(-c * t)
(a, bb, c), _ = curve_fit(f, np.array(t10), np.array(CA10), p0=[0.3, 1, 0.2])
pos = s.rows([('a', round(a, 9), '-', 'Solver variable', 'a_', 'goal'), ('b', round(bb, 9), '1/min', 'Solver variable', 'b_', 'goal'),
              ('c', round(c, 9), '1/min', 'Solver variable', 'c_', 'goal'), ('sum of squares, (b)', 0, '(mol/L)²', 'Solver objective (minimize)', 'SSexp', 'res', '0.000E+00')], fmt='0.0000')
r0, r1 = data_table(s, ['t (min)', 'CA', 't²', 't³', 't⁴', 'CA poly', 'CA exp', '−rA poly', '−rA exp'], [t10, CA10], extra=[
    lambda i, r, *_: '=A%d^2' % r, lambda i, r, *_: '=A%d^3' % r, lambda i, r, *_: '=A%d^4' % r,
    lambda i, r, *_: '=p0+p1*A{0}+p2*C{0}+p3*D{0}+p4*E{0}'.format(r), lambda i, r, *_: '=a_*EXP(-b_*A{0})+(1-a_)*EXP(-c_*A{0})'.format(r),
    lambda i, r, *_: '=-(p1+2*p2*A{0}+3*p3*C{0}+4*p4*D{0})'.format(r), lambda i, r, *_: '=a_*b_*EXP(-b_*A{0})+(1-a_)*c_*EXP(-c_*A{0})'.format(r)])
s.ws.cell(pos['SSexp'], 2).value = '=SUMXMY2(%s,%s)' % (rng('B', r0, r1), rng('G', r0, r1))
X = 'A%d:A%d,C%d:E%d' % (r0, r1, r0, r1)
s.rows([('p0', '=INDEX(LINEST(%s,A%d:E%d,TRUE,TRUE),1,6)' % (rng('B', r0, r1), r0, r1), '', 'LINEST on t, (B), t², t³, t⁴: the column B is skipped by using two ranges', 'p0', 'calc')], fmt='0.000000')
# LINEST needs contiguous x: put t in column A and t^2..t^4 in C:E -> use CHOOSE-free approach: a copy of t next to t^2
for r in range(r0, r1 + 1):
    s.ws.cell(r, 11, '=A%d' % r).number_format = '0.0'
    for j, L in enumerate('CDE'):
        s.ws.cell(r, 12 + j, '=%s%d' % (L, r)).number_format = '0.00'
s.ws.cell(r0 - 1, 11, 'x for LINEST: t, t², t³, t⁴').font = fI
Xr = 'K%d:N%d' % (r0, r1); Y = rng('B', r0, r1)
row = s.r - 1
s.ws.cell(row, 2).value = '=INDEX(LINEST(%s,%s,TRUE,TRUE),1,5)' % (Y, Xr); s.ws.cell(row, 4).value = 'polynomial coefficients from LINEST (columns K:N)'
s.rows([('p1', '=INDEX(LINEST(%s,%s,TRUE,TRUE),1,4)' % (Y, Xr), '', '', 'p1', 'calc'), ('p2', '=INDEX(LINEST(%s,%s,TRUE,TRUE),1,3)' % (Y, Xr), '', '', 'p2', 'calc'),
        ('p3', '=INDEX(LINEST(%s,%s,TRUE,TRUE),1,2)' % (Y, Xr), '', '', 'p3', 'calc'), ('p4', '=INDEX(LINEST(%s,%s,TRUE,TRUE),1,1)' % (Y, Xr), '', '', 'p4', 'calc'),
        ('max |dev.|, polynomial', '=SQRT(SUMPRODUCT(MAX((F{0}:F{1}-B{0}:B{1})^2)))'.format(r0, r1), 'mol/L', '', 'devP', 'res'),
        ('max |dev.|, exponentials', '=SQRT(SUMPRODUCT(MAX((G{0}:G{1}-B{0}:B{1})^2)))'.format(r0, r1), 'mol/L', '', 'devE', 'res')], fmt='0.000000', head=False)
b.solver_model(s.ws, s.ref(pos['SSexp']), "'Solution'!$B$%d:$B$%d" % (pos['a_'], pos['c_']))
s.chart(1, [8, 9], r0, r1, 'P4', '−rA from the two fitted curves', 't (min)', '−rA (mol/(L min))', names=['polynomial', 'exponentials'])
b.check('p4', P[0]); b.check('p1', P[3]); b.check('SSexp', float(((f(np.array(t10), a, bb, c) - CA10)**2).sum()), 1e-3)
b.check("'Solution'!I%d" % r0, a * bb + (1 - a) * c)
b.save()

# ---------------- Example 4.5
b = Book(CH, 'ex_4_5', 'Example 4.5 - Conversion from the volume change', 'A -> 3 R at constant T and p, 50% A in the feed, V/V0 = 1.40')
s = b.sheet('Solution', 'Example 4.5', 'V/V0 = 1 + εA XA, εA = ν̄ yA0, Eq. (4.12).')
s.rows([('yA0', 0.5, '-', '', 'yA0', 'in'), ('V/V0', 1.40, '-', '', 'VV0', 'in'), ('ν̄', 2, '-', 'A -> 3 R', 'nubar', 'in'),
        ('εA = ν̄ yA0', '=nubar*yA0', '-', '', 'epsA', 'res'), ('XA = (V/V0 − 1)/εA', '=(VV0-1)/epsA', '-', '', 'XA', 'res'),
        ('CA/CA0 = (1 − XA)/(1 + εA XA)', '=(1-XA)/(1+epsA*XA)', '-', '', 'CAr', 'res'),
        ('ξ per mol of feed', '=(VV0-1)/nubar', 'mol', 'without εA: n/n0 = V/V0', 'xi', 'calc'), ('XA = ξ/nA0', '=xi/yA0', '-', 'same value', None, 'calc')], fmt='0.000')
b.check('XA', 0.4); b.check('CAr', 0.6 / 1.4); b.save()

# ---------------- Example 4.6
b = Book(CH, 'ex_4_6', 'Example 4.6 - Integral method: first or second order?', 'DTBP data of Example 4.2; CA = (3 p0 − p)/(2 RT)')
s = b.sheet('Solution', 'Example 4.6', 'G(CA) against t through the origin: first order G = ln(CA0/CA), second order G = 1/CA − 1/CA0.')
s.rows([('RT', '=8.314*428', 'J/mol', '', 'RT', 'calc')], fmt='0.0')
r0, r1 = data_table(s, ['t (min)', 'p (Pa)', 'CA (mol/m3)', 'G 1st order', 'G 2nd order', 'residual 1st', 'residual 2nd'], [tp, [x * 1e3 for x in pp]],
                    fmt=['0', '0', '0.0000', '0.00000', '0.00000', '0.0000', '0.0000'], extra=[
    lambda i, r, r0, r1: '=(3*B$%d-B%d)/(2*RT)' % (r0, r), lambda i, r, r0, r1: '=LN(C$%d/C%d)' % (r0, r), lambda i, r, r0, r1: '=1/C%d-1/C$%d' % (r, r0),
    lambda i, r, *_: '=D%d-k_1*A%d' % (r, r), lambda i, r, *_: '=E%d-k_2*A%d' % (r, r)])
T_, G1, G2 = rng('A', r0, r1), rng('D', r0, r1), rng('E', r0, r1)
s.rows([('k, first order', origin(T_, G1), '1/min', 'Eq. (4.24)', 'k_1', 'res', '0.0000'), ('R², first order', r2_origin(T_, G1, 'k_1'), '-', '', 'R2_1', 'res', '0.000'),
        ('k, second order', origin(T_, G2), 'm3/(mol min)', '', 'k_2', 'res', '0.00000'), ('R², second order', r2_origin(T_, G2, 'k_2'), '-', 'systematic residuals', 'R2_2', 'res', '0.000')])
s.chart(1, [4, 5], r0, r1, 'I4', 'Integral method', 't (min)', 'G(CA)', names=['first order', 'second order'], marker=True)
b.check('k_1', 0.021, 2e-3); b.check('k_2', 0.01619, 2e-3); b.check('R2_2', 0.944, 2e-3); b.save()

# ---------------- Example 4.7
b = Book(CH, 'ex_4_7', 'Example 4.7 - Differential method with linear regression', '(a) order of the DTBP decomposition; (b) orders α, β of R1 of Example 4.1',
         [('Solution', 'ln r = ln k + n ln C with LINEST: coefficients, standard errors and 95% half-widths (t-Student, N − p degrees of freedom)')])
s = b.sheet('(a) DTBP', 'Example 4.7 (a) - order of the DTBP decomposition', 'Rates by centered differences at t = 5 ... 40 min.')
s.rows([('RT', '=8.314*428', 'J/mol', '', 'RT', 'calc')], fmt='0.0')
r0, r1 = data_table(s, ['t (min)', 'p (Pa)', 'CA (mol/m3)', '−dCA/dt', 'ln CA', 'ln r'], [tp, [x * 1e3 for x in pp]], fmt=['0', '0', '0.0000', '0.00000', '0.0000', '0.0000'], extra=[
    lambda i, r, r0, r1: '=(3*B$%d-B%d)/(2*RT)' % (r0, r), lambda i, r, r0, r1: ('=-(' + cd('A', 'C', r)[1:] + ')') if r0 < r < r1 else '',
    lambda i, r, r0, r1: '=LN(C%d)' % r if r0 < r < r1 else '', lambda i, r, r0, r1: '=LN(D%d)' % r if r0 < r < r1 else ''])
Y, X = rng('F', r0 + 1, r1 - 1), rng('E', r0 + 1, r1 - 1)
s.rows([('n', linest(Y, X, 1, 1), '-', 'slope', 'n_a', 'res'), ('ln k', linest(Y, X, 1, 2), '', 'intercept', 'lnk_a', 'calc'),
        ('k', '=EXP(lnk_a)', '1/min', '', 'k_a', 'res'), ('se(n)', linest(Y, X, 2, 1), '-', '', 'se_n', 'calc'),
        ('t (95%, N − 2 dof)', tq(r1 - r0 - 1 - 2), '-', '', 'tq_a', 'calc'), ('95% half-width of n', '=tq_a*se_n', '-', '', 'hw_a', 'res')], fmt='0.0000')
b.check('n_a', 0.987, 2e-3); b.check('hw_a', 0.007, 0.08); b.check('k_a', 0.0212, 3e-3)
s = b.sheet('(b) R1', 'Example 4.7 (b) - r1 = k1 CA^α CB^β', 'r1 = −dCA/dt by centered differences; LINEST on ln CA and ln CB.')
r0, r1 = data_table(s, ['t (min)', 'CA', 'CB', 'r1', 'ln CA', 'ln CB', 'ln r1', 'ln(r1/(CA CB))'], [t10, CA10, CB10], extra=[
    lambda i, r, r0, r1: ('=-(' + cd('A', 'B', r)[1:] + ')') if r0 < r < r1 else '', lambda i, r, r0, r1: '=LN(B%d)' % r if r0 < r < r1 else '',
    lambda i, r, r0, r1: '=LN(C%d)' % r if r0 < r < r1 else '', lambda i, r, r0, r1: '=LN(D%d)' % r if r0 < r < r1 else '',
    lambda i, r, r0, r1: '=G%d-E%d-F%d' % (r, r, r) if r0 < r < r1 else ''])
Y, X = rng('G', r0 + 1, r1 - 1), 'E%d:F%d' % (r0 + 1, r1 - 1)
s.rows([('α', linest(Y, X, 1, 2), '-', 'LINEST: last x first', 'alpha_', 'res'), ('β', linest(Y, X, 1, 1), '-', '', 'beta_', 'res'),
        ('ln k1', linest(Y, X, 1, 3), '', '', 'lnk1', 'calc'), ('k1', '=EXP(lnk1)', 'L/(mol min)', '', 'k1b', 'res'),
        ('t (95%, N − 3 dof)', tq(r1 - r0 - 1 - 3), '-', '', 'tq_b', 'calc'),
        ('95% half-width of α', '=tq_b*' + linest(Y, X, 2, 2)[1:], '-', '', 'hw_al', 'res'), ('95% half-width of β', '=tq_b*' + linest(Y, X, 2, 1)[1:], '-', '', 'hw_be', 'res'),
        ('k1 with α = β = 1', '=EXP(AVERAGE(%s))' % rng('H', r0 + 1, r1 - 1), 'L/(mol min)', '', 'k1_11', 'res')], fmt='0.000')
b.check('alpha_', 0.90, 1e-2); b.check('beta_', 1.27, 1e-2); b.check('hw_be', 0.57, 2e-2); b.check('k1_11', 0.50, 2e-2); b.save()

# ---------------- Example 4.8
CS = [0.5, 1, 2, 4, 8, 16, 32]; rr = [.0231, .0388, .0680, .0980, .1373, .1584, .1796]
mm = lambda C, rmax, KM: rmax * C / (KM + C)
Pn, cov = curve_fit(mm, np.array(CS), np.array(rr), p0=[0.19, 3.7])
b = Book(CH, 'ex_4_8', 'Example 4.8 - Michaelis-Menten parameters', 'Lineweaver-Burk linearization and non-linear least squares',
         [('Solution', 'Lineweaver-Burk with LINEST; non-linear fit with Solver (minimize the sum of squares changing the yellow cells)'),
          ('', 'standard errors of the non-linear fit from the Jacobian J (analytic derivatives): cov = s² (JᵀJ)⁻¹')])
s = b.sheet('Solution', 'Example 4.8', 'r = rmax CS/(KM + CS)')
pos = s.rows([('rmax (non-linear)', round(Pn[0], 9), 'mmol/(L min)', 'Solver variable', 'rmax', 'goal'), ('KM (non-linear)', round(Pn[1], 9), 'mmol/L', 'Solver variable', 'KM', 'goal'),
              ('sum of squares', 0, '', 'Solver objective', 'SSnl', 'res', '0.000E+00')], fmt='0.0000')
r0, r1 = data_table(s, ['CS (mmol/L)', 'r', '1/CS', '1/r', 'r model', 'J1 = ∂r/∂rmax', 'J2 = ∂r/∂KM'], [CS, rr], fmt='0.00000', extra=[
    lambda i, r, *_: '=1/A%d' % r, lambda i, r, *_: '=1/B%d' % r, lambda i, r, *_: '=rmax*A%d/(KM+A%d)' % (r, r),
    lambda i, r, *_: '=A%d/(KM+A%d)' % (r, r), lambda i, r, *_: '=-rmax*A%d/(KM+A%d)^2' % (r, r)])
s.ws.cell(pos['SSnl'], 2).value = '=SUMXMY2(%s,%s)' % (rng('B', r0, r1), rng('E', r0, r1))
b.solver_model(s.ws, s.ref(pos['SSnl']), "'Solution'!$B$%d:$B$%d" % (pos['rmax'], pos['KM']))
Y, X = rng('D', r0, r1), rng('C', r0, r1); J1, J2 = rng('F', r0, r1), rng('G', r0, r1)
s.rows([('slope (LB)', linest(Y, X, 1, 1), '', '1/r = 1/rmax + (KM/rmax)(1/CS)', 'sLB', 'calc'), ('intercept (LB)', linest(Y, X, 1, 2), '', '', 'iLB', 'calc'),
        ('rmax (LB)', '=1/iLB', 'mmol/(L min)', '', 'rmaxLB', 'res'), ('KM (LB)', '=sLB/iLB', 'mmol/L', '', 'KMLB', 'res'),
        ('s² = SS/(N − 2)', '=SSnl/(%d-2)' % len(CS), '', '', 's2', 'calc', '0.000E+00'),
        ('Σ J1²', '=SUMSQ(%s)' % J1, '', 'JᵀJ', 'JtJ11', 'calc'), ('Σ J1 J2', '=SUMPRODUCT(%s,%s)' % (J1, J2), '', '', 'JtJ12', 'calc'), ('Σ J2²', '=SUMSQ(%s)' % J2, '', '', 'JtJ22', 'calc'),
        ('det JᵀJ', '=JtJ11*JtJ22-JtJ12^2', '', '', 'detJ', 'calc', '0.000E+00'),
        ('t (95%, 5 dof)', tq(len(CS) - 2), '', '', 'tq5', 'calc'),
        ('95% half-width rmax', '=tq5*SQRT(s2*JtJ22/detJ)', 'mmol/(L min)', '', 'hw_r', 'res'), ('95% half-width KM', '=tq5*SQRT(s2*JtJ11/detJ)', 'mmol/L', '', 'hw_K', 'res')], fmt='0.00000')
s.chart(1, [2, 5], r0, r1, 'J4', 'Michaelis-Menten fit', 'CS (mmol/L)', 'r', names=['data', 'model'])
b.check('rmaxLB', 0.192, 3e-3); b.check('KMLB', 3.71, 3e-3); b.check('hw_K', 2.571 * np.sqrt(cov[1, 1]), 2e-2); b.check('hw_r', 2.571 * np.sqrt(cov[0, 0]), 2e-2)
b.save()


# ---------------- Examples 4.9-4.12: constant pressure (volume measured) or constant volume
def varvol(fname, title, sub, t, CA, v, G1, G2, rcol1, rcol2, notes, checks, n_on=True, korder=1):
    b = Book(CH, fname, title, sub, [('Solution', notes)])
    s = b.sheet('Solution', title, notes)
    pos = s.rows([('CA0', CA[0], 'mol/m3', '', 'C0', 'in')], fmt='0.00')
    r0, r1 = data_table(s, ['t', 'CA (constant V run)', 'V/V0 (constant p run)', 'G1', 'G2', 'r1', 'x1', 'r2', 'x2', 'ln x1', 'ln r1', 'ln x2', 'ln r2'],
                        [t, CA, v], fmt='0.0000', extra=[G1, G2, rcol1[0], rcol1[1], rcol2[0], rcol2[1],
                                                         lambda i, r, r0, r1: '=LN(G%d)' % r if r0 < r < r1 else '', lambda i, r, r0, r1: '=LN(F%d)' % r if r0 < r < r1 else '',
                                                         lambda i, r, r0, r1: '=LN(I%d)' % r if r0 < r < r1 else '', lambda i, r, r0, r1: '=LN(H%d)' % r if r0 < r < r1 else ''])
    T_ = rng('A', r0, r1); i0, i1 = r0 + 1, r1 - 1
    rows = [('k, integral method (CA data)', origin(T_, rng('D', r0, r1)), '', 'G1 against t through the origin', 'kI1', 'res'),
            ('k, integral method (V data)', origin(T_, rng('E', r0, r1)), '', 'G2 against t', 'kI2', 'res')]
    if n_on:
        rows += [('n, differential (CA data)', linest(rng('K', i0, i1), rng('J', i0, i1), 1, 1), '-', 'slope of ln r against ln C', 'nD1', 'res'),
                 ('n, differential (V data)', linest(rng('M', i0, i1), rng('L', i0, i1), 1, 1), '-', '', 'nD2', 'res')]
    rows += [('k, differential (CA data)', '=SUMPRODUCT(%s,%s)/SUMSQ(%s)' % (rng('G', i0, i1), rng('F', i0, i1), rng('G', i0, i1)), '', 'r = k x through the origin', 'kD1', 'res'),
             ('k, differential (V data)', '=SUMPRODUCT(%s,%s)/SUMSQ(%s)' % (rng('I', i0, i1), rng('H', i0, i1), rng('I', i0, i1)), '', '', 'kD2', 'res')]
    s.rows(rows, fmt='0.00000')
    for k, v_ in checks.items(): b.check(k, v_, 3e-3)
    return b, s, r0, r1


g = lambda f: (lambda i, r, r0, r1: f.format(r=r, r0=r0))
cdc = lambda col, sign='-', mult='': (lambda i, r, r0, r1: ('=' + sign + mult + '(' + cd('A', col, r)[1:] + ')') if r0 < r < r1 else '')
inner = lambda f: (lambda i, r, r0, r1: f.format(r=r, r0=r0) if r0 < r < r1 else '')
# 4.9: A -> 2R, zero order
b, s, r0, r1 = varvol('ex_4_9', 'Example 4.9 - Zero order at constant volume and at constant pressure', 'A -> 2 R (ν̄ = 1); CA measured at constant V, V/V0 at constant p',
                      [0, 2, 4, 6, 8, 10, 12, 15, 18, 22], [24.06, 22.54, 20.89, 19.13, 17.75, 16.10, 14.40, 12.11, 9.69, 6.49],
                      [1, 1.066, 1.140, 1.220, 1.300, 1.394, 1.489, 1.649, 1.822, 2.081],
                      g('=C0-B{r}'), g('=C0*LN(C{r})'), (cdc('B'), inner('=1')), (lambda i, r, r0, r1: ('=C0*(' + cd('A', 'N', r)[1:] + ')') if r0 < r < r1 else '', inner('=1')),
                      'Zero order: G1 = CA0 − CA (Eq. 4.28), G2 = (CA0/ν̄) ln(V/V0) (Eq. 4.29); r from centered differences, r = (CA0/ν̄) d ln(V/V0)/dt (Eq. 4.14). '
                      'Column N = ln(V/V0); differential order from ln r against ln CA (CA = CA0 (2 − V/V0)/(V/V0) at constant p).',
                      dict(kI1=0.799, kI2=0.800), n_on=False)
for r in range(r0, r1 + 1): s.ws.cell(r, 14, '=LN(C%d)' % r)
s.ws.cell(r0 - 1, 14, 'ln(V/V0)').font = fB
# the x columns for the order: CA at constant V and CA at constant p
for r in range(r0 + 1, r1):
    s.ws.cell(r, 7, '=B%d' % r); s.ws.cell(r, 9, '=C0*(2-C%d)/C%d' % (r, r))
s.ws.cell(r0 - 1, 7, 'CA (V)').font = fW; s.ws.cell(r0 - 1, 9, 'CA (p)').font = fW
i0, i1 = r0 + 1, r1 - 1
s.rows([('n, differential (CA data)', linest(rng('K', i0, i1), rng('J', i0, i1), 1, 1), '-', 'about 0', 'nD1', 'res'),
        ('n, differential (V data)', linest(rng('M', i0, i1), rng('L', i0, i1), 1, 1), '-', 'about 0', 'nD2', 'res'),
        ('mean r (CA data)', '=AVERAGE(%s)' % rng('F', i0, i1), 'mol/(m3 min)', 'zero order: r = k', 'mr1', 'res'),
        ('mean r (V data)', '=AVERAGE(%s)' % rng('H', i0, i1), 'mol/(m3 min)', '', 'mr2', 'res')], fmt='0.0000', head=False)
b.check('mr1', 0.804, 3e-3); b.check('mr2', 0.803, 3e-3); b.check('nD1', 0.010, 1); b.save()

# 4.10: A -> 2R, first order
b, s, r0, r1 = varvol('ex_4_10', 'Example 4.10 - First order at constant volume and at constant pressure', 'A -> 2 R from pure A (ν̄ = 1)',
                      [0, 2, 4, 6, 8, 10, 12, 15, 18, 22], [24.06, 19.78, 16.16, 13.07, 10.90, 8.89, 7.19, 5.43, 4.01, 2.69],
                      [1, 1.179, 1.327, 1.451, 1.546, 1.632, 1.697, 1.779, 1.837, 1.892],
                      g('=LN(B${r0}/B{r})'), g('=-LN(1-(C{r}-1))'), (cdc('B'), inner('=B{r}')),
                      (lambda i, r, r0, r1: ('=C0*(' + cd('A', 'N', r)[1:] + ')') if r0 < r < r1 else '', inner('=C0*(1-(C{r}-1))/C{r}')),
                      'First order: G1 = ln(CA0/CA), G2 = −ln(1 − XA) with XA = (V/V0 − 1)/ν̄ (Eq. 4.11); r = (CA0/ν̄) d ln(V/V0)/dt, CA = CA0 (1 − XA)/(V/V0). Column N = ln(V/V0).',
                      dict(kI1=0.0997, kI2=0.1006, nD1=0.997, nD2=0.982, kD1=0.1009, kD2=0.1017))
for r in range(r0, r1 + 1): s.ws.cell(r, 14, '=LN(C%d)' % r)
s.ws.cell(r0 - 1, 14, 'ln(V/V0)').font = fB
b.save()

# 4.11: 2A -> R, second order, eps = -0.5
b, s, r0, r1 = varvol('ex_4_11', 'Example 4.11 - Second order with a decrease of volume', '2 A -> R from pure A (εA = −0.5)',
                      [0, 2, 4, 6, 8, 10, 14, 18, 24, 30], [24.06, 20.26, 17.40, 15.12, 13.68, 12.30, 10.20, 8.86, 7.31, 6.22],
                      [1, .914, .850, .802, .759, .732, .683, .654, .621, .600],
                      g('=0.5*(1/B{r}-1/C0)'), g('=((1-0.5)*(2*(1-C{r}))/(1-2*(1-C{r}))-0.5*LN(1-2*(1-C{r})))/(2*C0)'),
                      (cdc('B', '-', '0.5*'), inner('=B{r}^2')), (lambda i, r, r0, r1: ('=-C0*(' + cd('A', 'N', r)[1:] + ')') if r0 < r < r1 else '',
                                                                 inner('=(C0*(1-2*(1-C{r}))/C{r})^2')),
                      'Second order, r = −(1/2) dCA/dt = k CA²: G1 = (1/CA − 1/CA0)/2 (Eq. 4.31); G2 from Eq. (4.32) with XA = 2(1 − V/V0); r = −CA0 d ln(V/V0)/dt (ν̄ = −1). '
                      'Columns G and I are CA² (x for k); the order uses ln CA = ln √x. Column N = ln(V/V0).',
                      dict(kI1=0.001988, kI2=0.001971, kD1=0.002042, kD2=0.002022), n_on=False)
for r in range(r0, r1 + 1): s.ws.cell(r, 14, '=LN(C%d)' % r)
for r in range(r0 + 1, r1):
    s.ws.cell(r, 10, '=LN(SQRT(G%d))' % r); s.ws.cell(r, 12, '=LN(SQRT(I%d))' % r)
s.ws.cell(r0 - 1, 14, 'ln(V/V0)').font = fB
i0, i1 = r0 + 1, r1 - 1
s.rows([('n, differential (CA data)', linest(rng('K', i0, i1), rng('J', i0, i1), 1, 1), '-', '', 'nD1', 'res'),
        ('n, differential (V data)', linest(rng('M', i0, i1), rng('L', i0, i1), 1, 1), '-', '', 'nD2', 'res')], fmt='0.000', head=False)
b.check('nD1', 2.01, 3e-3); b.check('nD2', 2.07, 3e-3); b.save()

# 4.12: A + B -> R, CB0 = 2 CA0
b, s, r0, r1 = varvol('ex_4_12', 'Example 4.12 - A + B -> R with B in excess', 'r = k CA CB, CB0 = 2 CA0, n0 = 24.06 mol (V0 = 1 m3), ν̄ = −1',
                      [0, 1, 2, 3, 4, 6, 8, 10, 13, 16], [8.02, 6.95, 5.98, 5.06, 4.66, 3.63, 2.81, 2.38, 1.75, 1.32],
                      [1, .949, .908, .876, .843, .802, .768, .747, .722, .706],
                      g('=LN((B{r}+CB0-C0)*C0/(B{r}*CB0))/(CB0-C0)'),
                      g('=((1-C0/n0)*LN(C0/(C0-n0*(1-C{r})))-(1-CB0/n0)*LN(CB0/(CB0-n0*(1-C{r}))))/(CB0-C0)'),
                      (cdc('B'), inner('=B{r}*(B{r}+CB0-C0)')), (lambda i, r, r0, r1: ('=-n0*(' + cd('A', 'N', r)[1:] + ')') if r0 < r < r1 else '',
                                                                inner('=(C0-n0*(1-C{r}))*(CB0-n0*(1-C{r}))/C{r}^2')),
                      'G1 from Eq. (4.33), G2 from Eq. (4.34) with ξ = n0 (1 − V/V0); r = −n0 d ln(V/V0)/dt (per unit V0); x = CA CB.',
                      dict(kI1=0.009871, kI2=0.009786, kD1=0.009964, kD2=0.01026), n_on=False)
for r in range(r0, r1 + 1): s.ws.cell(r, 14, '=LN(C%d)' % r)
s.ws.cell(r0 - 1, 14, 'ln(V/V0)').font = fB
s.rows([('CB0', 16.04, 'mol/m3', '', 'CB0', 'in'), ('n0', 24.06, 'mol', 'V0 = 1 m3', 'n0', 'in')], head=False)
b.save()
print('chapter 4 (a) done')
