"""Excel workbooks of Chapter 5 (examples 5.1-5.7, problems 5.1-5.10; 5.5 is a demonstration)."""
from ch04_tools import *
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import quad, solve_ivp

CH = 'ch05'

# ---------------- Example 5.1 and Problem 5.1: batch reactor, productivity
b = Book(CH, 'ex_5_1', 'Example 5.1 - Batch reactor: size and optimal productivity', 'A + B -> R, second order with CA0 = CB0 = 2 kmol/m3, k = 1 m3/(kmol h); 100 kmol R/day, dead time 1.5 h',
         [('Solution', '(a) XA = 0.90; (b) maximum productivity: a tr² = td (analytic); the yellow cell can also be found with Solver (maximize P)')])
s = b.sheet('Solution', 'Example 5.1', 'XA/(1 − XA) = k CA0 tr (Table 4.3); batches per day = 24/(tr + td); V = nR per batch/(CA0 XA); P = CA0 XA/(tr + td).')
s.rows([('k', 1.0, 'm3/(kmol h)', '', 'k_', 'in'), ('CA0', 2.0, 'kmol/m3', '', 'CA0', 'in'), ('td', 1.5, 'h', 'dead time', 'td', 'in'),
        ('production of R', 100, 'kmol/day', '', 'nRd', 'in'), ('a = k CA0', '=k_*CA0', '1/h', '', 'a_', 'calc')], fmt='0.000')
Xo = np.sqrt(1.5 / 2) * 2 / (1 + np.sqrt(1.5 / 2) * 2)
s.header(['', '(a) XA = 0.90', '(b) optimum'])
r = s.r; ws = s.ws
for i, l in enumerate(['XA', 'tr (h)', 'batches per day', 'V (m3)', 'P (kmol/(m3 h))']): ws.cell(r + i, 1, l).font = fN
for j, (c, X) in enumerate((('B', 0.9), ('C', '=a_*SQRT(td/a_)/(1+a_*SQRT(td/a_))'))):
    vals = [X, '={0}{1}/(1-{0}{1})/a_'.format(c, r), '=24/({0}{1}+td)'.format(c, r + 1), '=nRd/{0}{1}/(CA0*{0}{2})'.format(c, r + 2, r), '=CA0*{0}{1}/({0}{2}+td)'.format(c, r, r + 1)]
    for i, v in enumerate(vals):
        cc = ws.cell(r + i, 2 + j, v); cc.border = BOX; cc.number_format = '0.000'; cc.font = fN
    ws.cell(r + 3, 2 + j).fill = RES; ws.cell(r + 4, 2 + j).fill = RES
ws.cell(r, 2).font = fBlue
s.r = r + 6
s.note('(b): dP/dtr = 0 gives a tr² = td, i.e. tr = √(td/a).')
b.check("'Solution'!B%d" % (r + 3), 13.888889, 1e-3); b.check("'Solution'!C%d" % r, Xo); b.check("'Solution'!C%d" % (r + 4), 0.536, 3e-3); b.save()

b = Book(CH, 'pr_5_1', 'Problem 5.1 - Batch reactor for a first-order reaction', 'k = 0.20 1/h, CA0 = 1.5 kmol/m3, td = 1 h, 50 kmol R/day',
         [('Solution', 'Optimum of the productivity: Goal Seek on dP/dtr = 0, i.e. exp(k tr) − 1 − k (tr + td) = 0 (yellow cell)')])
s = b.sheet('Solution', 'Problem 5.1', 'XA = 1 − exp(−k tr).')
topt = brentq(lambda t: np.exp(0.2 * t) - 1 - 0.2 * (t + 1), 0.1, 50)
pos = s.rows([('k', 0.20, '1/h', '', 'k_', 'in'), ('CA0', 1.5, 'kmol/m3', '', 'CA0', 'in'), ('td', 1.0, 'h', '', 'td', 'in'), ('production', 50, 'kmol/day', '', 'nRd', 'in'),
              ('tr optimum', round(topt, 10), 'h', 'Goal Seek variable', 'topt', 'goal'), ('exp(k tr) − 1 − k (tr + td)', '=EXP(k_*topt)-1-k_*(topt+td)', '-', 'must be 0', 'resid', 'res', '0.0E+00')], fmt='0.000')
s.header(['', 'XA = 0.95', 'optimum'])
r = s.r
for i, l in enumerate(['tr (h)', 'XA', 'batches per day', 'V (m3)', 'R per batch (kmol)', 'P (kmol/(m3 h))']): ws = s.ws; ws.cell(r + i, 1, l).font = fN
for j, (c, tr) in enumerate((('B', '=LN(20)/k_'), ('C', '=topt'))):
    vals = [tr, '=1-EXP(-k_*{0}{1})'.format(c, r), '=24/({0}{1}+td)'.format(c, r), '=nRd/{0}{1}/(CA0*{0}{2})'.format(c, r + 2, r + 1), '=nRd/{0}{1}'.format(c, r + 2),
            '=CA0*{0}{1}/({0}{2}+td)'.format(c, r + 1, r)]
    for i, v in enumerate(vals):
        cc = s.ws.cell(r + i, 2 + j, v); cc.border = BOX; cc.number_format = '0.000'
    s.ws.cell(r + 3, 2 + j).fill = RES
s.r = r + 7
b.check("'Solution'!B%d" % (r + 3), 23.360616); b.check("'Solution'!C%d" % (r + 3), 12.30729); b.check('resid', 0); b.save()

# ---------------- Example 5.2
b = Book(CH, 'ex_5_2', 'Example 5.2 - CSTR and PFR volumes', 'V̇0 = 10 L/min, CA0 = 1 mol/L, XA = 0.90: (a) first order; (b) second order')
s = b.sheet('Solution', 'Example 5.2', 'Da = kA CA0^(n−1) τ: first order CSTR X/(1 − X), PFR −ln(1 − X); second order CSTR X/(1 − X)², PFR X/(1 − X).')
s.rows([('V̇0', 10, 'L/min', '', 'v0', 'in'), ('CA0', 1.0, 'mol/L', '', 'CA0', 'in'), ('XA', 0.9, '-', '', 'X_', 'in'),
        ('kA, (a)', 0.10, '1/min', 'first order', 'kA1', 'in'), ('k, (b)', 0.05, 'L/(mol min)', '2 A -> R: kA = 2 k', 'k2', 'in'),
        ('(a) V CSTR', '=v0*X_/(1-X_)/kA1', 'L', '', 'VC1', 'res', '0'), ('(a) V PFR', '=v0*LN(1/(1-X_))/kA1', 'L', '', 'VP1', 'res', '0'), ('(a) ratio', '=VC1/VP1', '-', '', None, 'calc', '0.00'),
        ('(b) V CSTR', '=v0*X_/(1-X_)^2/(2*k2*CA0)', 'L', '', 'VC2', 'res', '0'), ('(b) V PFR', '=v0*X_/(1-X_)/(2*k2*CA0)', 'L', '', 'VP2', 'res', '0'),
        ('(b) ratio', '=VC2/VP2', '-', '', None, 'calc', '0.00')], fmt='0.000')
b.check('VC1', 900); b.check('VP1', 230.2585); b.check('VC2', 9000); b.save()

# ---------------- Example 5.3
b = Book(CH, 'ex_5_3', 'Example 5.3 - PFR with a change in the number of moles', 'A -> 2 R, pure A at 500 K and 1 bar, nA0 = 1 mol/s, k = 0.050 1/s, XA = 0.90',
         [('Solution', 'Eq. (5.11) and the same volume from V = ∫dξ/r by the trapezoidal rule; Goal Seek for the conversion if εA is neglected in the design')])
s = b.sheet('Solution', 'Example 5.3', 'k τ = (1 + εA) ln(1/(1 − X)) − εA X, τ = V/v0.')
Xe0 = brentq(lambda X: 2 * np.log(1 / (1 - X)) - X - np.log(10), 0.01, 0.999)
pos = s.rows([('k', 0.05, '1/s', '', 'k_', 'in'), ('nA0', 1.0, 'mol/s', '', 'nA0', 'in'), ('XA', 0.9, '-', '', 'X_', 'in'), ('εA', 1.0, '-', 'ν̄ = 1, pure A', 'eps', 'in'),
              ('C0 = p/(RT)', '=1E5/(8.314*500)', 'mol/m3', '', 'C0', 'calc'), ('V̇0', '=nA0/C0', 'm3/s', '', 'v0', 'calc'),
              ('V, Eq. (5.11)', '=((1+eps)*LN(1/(1-X_))-eps*X_)/k_*v0', 'm3', '', 'V_', 'res'),
              ('V if εA is neglected', '=LN(1/(1-X_))/k_*v0', 'm3', '', 'Vno', 'res'),
              ('X reached with V0', round(Xe0, 10), '-', 'Goal Seek variable', 'Xr', 'goal'),
              ('residual', '=(1+eps)*LN(1/(1-Xr))-eps*Xr-k_*Vno/v0', '-', 'must be 0', 'res0', 'res', '0.0E+00')], fmt='0.0000')
r0, r1 = s.table(['ξ (mol/s)', 'r (mol/(m3 s))', '1/r', 'V = ∫dξ/r (m3)'], 46, [lambda i, r: '=%d*X_*nA0/45' % i, lambda i, r: '=k_*C0*(nA0-A%d)/(nA0+A%d)' % (r, r),
                 lambda i, r: '=1/B%d' % r, lambda i, r: 0 if i == 0 else '=D%d+(A%d-A%d)*(C%d+C%d)/2' % (r - 1, r, r - 1, r, r - 1)], fmt='0.00000')
s.mark(r1, 4, name='Vtrap')
b.check('V_', 3.080478); b.check('Vtrap', 3.080478, 2e-3); b.check('Xr', Xe0); b.check('res0', 0); b.save()

# ---------------- Example 5.4, Problem 5.6: CSTRs in series
b = Book(CH, 'ex_5_4', 'Example 5.4 - CSTRs in series', 'First order, XA = 0.90: k τ_total for N tanks of equal volume, Eq. (5.12)')
s = b.sheet('Solution', 'Example 5.4', 'k τ = N [(1 − X)^(−1/N) − 1].')
s.rows([('XA', 0.9, '-', '', 'X_', 'in'), ('k τ, PFR', '=LN(1/(1-X_))', '-', '', 'ktP', 'res')], fmt='0.000')
r0, r1 = s.table(['N', 'k τ', 'ratio to PFR'], 6, [lambda i, r: [1, 2, 3, 4, 5, 10][i], lambda i, r: '=A%d*((1-X_)^(-1/A%d)-1)' % (r, r), lambda i, r: '=B%d/ktP' % r], fmt='0.000')
for r in range(r0, r1 + 1): s.ws.cell(r, 1).font = fBlue
s.chart(1, [3], r0, r1, 'F4', 'Volume ratio to the PFR', 'N', 'ratio', marker=True, w=12, h=7)
b.check("'Solution'!B%d" % (r0 + 1), 4.3246, 1e-3); b.check("'Solution'!C%d" % r1, 1.124499); b.save()

b = Book(CH, 'pr_5_6', 'Problem 5.6 - One CSTR, three CSTRs, PFR', 'First order, k = 0.25 1/min, XA = 0.95, V̇0 = 20 L/min')
s = b.sheet('Solution', 'Problem 5.6', '')
s.rows([('k', 0.25, '1/min', '', 'k_', 'in'), ('XA', 0.95, '-', '', 'X_', 'in'), ('V̇0', 20, 'L/min', '', 'v0', 'in'),
        ('V, one CSTR', '=v0*X_/(1-X_)/k_', 'L', '', 'V1', 'res', '0'), ('V, three CSTRs (total)', '=v0*3*((1-X_)^(-1/3)-1)/k_', 'L', '', 'V3', 'res', '0'),
        ('V of each tank', '=V3/3', 'L', '', None, 'calc', '0'), ('V, PFR', '=v0*LN(1/(1-X_))/k_', 'L', '', 'VP', 'res', '0')], fmt='0.000')
b.check('V1', 1520); b.check('V3', 20 * 3 * (20**(1 / 3) - 1) / 0.25); b.check('VP', 20 * np.log(20) / 0.25); b.save()

# ---------------- Example 5.5, Problem 5.7: order of reactors in series
b = Book(CH, 'ex_5_5', 'Example 5.5 - PFR and CSTR in series: which comes first?', 'Second order, Da = kA CA0 τ = 1 for each reactor')
s = b.sheet('Solution', 'Example 5.5', 'c = CA/CA0. PFR: 1/c_out = 1/c_in + Da; CSTR: c_in − c = Da c², c = (−1 + √(1 + 4 Da c_in))/(2 Da).')
s.rows([('Da', 1.0, '-', 'each reactor', 'Da', 'in'),
        ('PFR first: c after the PFR', '=1/(1/1+Da)', '-', '', 'c1', 'calc'), ('then the CSTR', '=(-1+SQRT(1+4*Da*c1))/(2*Da)', '-', '', 'c2', 'calc'),
        ('X, PFR first', '=1-c2', '-', '', 'XPC', 'res'),
        ('CSTR first: c after the CSTR', '=(-1+SQRT(1+4*Da*1))/(2*Da)', '-', '', 'c3', 'calc'), ('then the PFR', '=1/(1/c3+Da)', '-', '', 'c4', 'calc'),
        ('X, CSTR first', '=1-c4', '-', 'for n > 1 the PFR should come first', 'XCP', 'res')], fmt='0.0000')
b.check('XPC', 0.634, 2e-3); b.check('XCP', 0.618, 2e-3); b.save()

b = Book(CH, 'pr_5_7', 'Problem 5.7 - Order of the reactors for n = 1/2', 'Half order, Da = kA CA0^(−1/2) τ = 1 for each reactor',
         [('Solution', 'the CSTR equation c_in − c = Da √c is solved for √c: √c = (−Da + √(Da² + 4 c_in))/2')])
s = b.sheet('Solution', 'Problem 5.7', 'PFR: √c_out = √c_in − Da/2.')
s.rows([('Da', 1.0, '-', '', 'Da', 'in'),
        ('PFR first: c', '=(SQRT(1)-Da/2)^2', '-', '', 'c1', 'calc'), ('then CSTR', '=((-Da+SQRT(Da^2+4*c1))/2)^2', '-', '', 'c2', 'calc'), ('X, PFR first', '=1-c2', '-', '', 'XPC', 'res'),
        ('CSTR first: c', '=((-Da+SQRT(Da^2+4))/2)^2', '-', '', 'c3', 'calc'), ('then PFR', '=(SQRT(c3)-Da/2)^2', '-', '', 'c4', 'calc'),
        ('X, CSTR first', '=1-c4', '-', 'for n < 1 the CSTR should come first', 'XCP', 'res')], fmt='0.0000')
b.check('XPC', 0.957, 2e-3); b.check('XCP', 0.986, 2e-3); b.save()


# ---------------- Example 5.6, Problem 5.8: autocatalytic reaction, recycle
def auto(fname, title, Xf, R0, Rs):
    b = Book(CH, fname, title, 'A + R -> 2 R, r = k CA CR, k = 0.50 L/(mol min), CA0 = 1 mol/L, pure A, XA = %g' % Xf,
             [('Solution', 'τ for the PFR with recycle from the analytic integral; Solver: minimize τ changing R (yellow)')])
    s = b.sheet('Solution', title, '∫ dX/(X(1 − X)) = ln(X/(1 − X)); τ(R) = (R + 1) CA0 ∫_{X1}^{Xf} dX/r, X1 = R Xf/(R + 1), Eq. (5.13).')
    o = minimize_scalar(lambda R: (R + 1) / 0.5 * (np.log(Xf / (1 - Xf)) - np.log(R * Xf / (R + 1) / (1 - R * Xf / (R + 1)))), bounds=(0.01, 10), method='bounded')
    pos = s.rows([('k', 0.5, 'L/(mol min)', '', 'k_', 'in'), ('CA0', 1.0, 'mol/L', '', 'CA0', 'in'), ('Xf', Xf, '-', '', 'Xf', 'in'),
                  ('(a) τ, CSTR', '=CA0*Xf/(k_*CA0^2*Xf*(1-Xf))', 'min', '', 'tC', 'res', '0.00'),
                  ('(b) τ, CSTR to X = 0.5', '=CA0*0.5/(k_*CA0^2*0.25)', 'min', 'maximum rate', 't1', 'calc', '0.00'),
                  ('(b) τ, then PFR', '=1/(k_*CA0)*(LN(Xf/(1-Xf))-LN(0.5/0.5))', 'min', '', 't2', 'calc', '0.00'),
                  ('(b) τ, CSTR + PFR', '=t1+t2', 'min', '', 'tCP', 'res', '0.00'),
                  ('(c) R', round(o.x, 9), '-', 'Solver variable', 'Rr', 'goal'), ('X1 = R Xf/(R + 1)', '=Rr*Xf/(Rr+1)', '-', '', 'X1', 'calc'),
                  ('(c) τ', '=(Rr+1)/(k_*CA0)*(LN(Xf/(1-Xf))-LN(X1/(1-X1)))', 'min', 'Solver objective (minimize)', 'tR', 'res', '0.000'),
                  ('1/r at the inlet', '=1/(k_*CA0^2*X1*(1-X1))', 'L min/mol', 'at the optimum = mean of 1/r', 'invin', 'calc', '0.00'),
                  ('mean 1/r between X1 and Xf', '=(LN(Xf/(1-Xf))-LN(X1/(1-X1)))/(k_*CA0^2)/(Xf-X1)', 'L min/mol', '', 'invm', 'calc', '0.00')], fmt='0.0000')
    b.solver_model(s.ws, s.ref(pos['tR']), s.ref(pos['Rr']), cons=[(s.ref(pos['Rr']), 3, 0.001)])
    r0, r1 = s.table(['R', 'X1', 'τ (min)'], len(Rs), [lambda i, r: Rs[i], lambda i, r: '=A%d*Xf/(A%d+1)' % (r, r),
                     lambda i, r: '=(A{0}+1)/(k_*CA0)*(LN(Xf/(1-Xf))-LN(B{0}/(1-B{0})))'.format(r)], fmt='0.000')
    for r in range(r0, r1 + 1): s.ws.cell(r, 1).font = fBlue
    s.chart(1, [3], r0, r1, 'F4', 'τ of the PFR with recycle', 'R', 'τ (min)', marker=True, w=12, h=7)
    b.check('tR', o.fun); b.check('tCP', 4 + 2 * np.log(Xf / (1 - Xf))); b.check('tC', Xf / (0.5 * Xf * (1 - Xf)))
    return b


auto('ex_5_6', 'Example 5.6 - Autocatalytic reaction: CSTR, CSTR + PFR, PFR with recycle', 0.9, 0.43, [0.05, 0.2, 0.5, 1, 2]).save()
auto('pr_5_8', 'Problem 5.8 - Autocatalytic reaction with XA = 0.95', 0.95, 0.31, [0.1, 0.2, 0.3, 0.5, 1.0]).save()


# ---------------- Example 5.7, Problem 5.10: semibatch reactor (Euler)
def semibatch(fname, title, tf, dts):
    k, CBf = 2.0, 4.0; vf = 0.5 / tf
    def rhs(t, y):
        f = lambda t_: vf if t_ < tf else 0
        nA, nB, V = y; rV = k * nA * nB / V; return [-rV, f(t) * CBf - rV, f(t)]
    sol = solve_ivp(rhs, (0, 3), [2, 0, 1], max_step=0.002, rtol=1e-10, dense_output=True)
    b = Book(CH, fname, title, 'A + B -> R, k = 2 m3/(kmol h); 2 kmol of A in 1 m3, 0.5 m3 of B solution (4 kmol/m3) fed in %g h' % tf,
             [('Semibatch', 'explicit Euler, Eqs. (5.14); change Δt (blue) to see its effect: the table covers 3 h only for Δt = 3/n'),
              ('Batch', 'all mixed at t = 0 (1.5 m3): analytic solution of the second-order batch with CA = CB')])
    s = b.sheet('Semibatch', title, 'dnA/dt = −rV, dnB/dt = vf CBf − rV, dV/dt = vf (during the feed), rV = k nA nB/V.')
    dt = dts[-1]; n = int(round(3 / dt))
    pos = s.rows([('k', k, 'm3/(kmol h)', '', 'k_', 'in'), ('V̇feed', vf, 'm3/h', 'feed rate', 'vf', 'in'), ('CBf', CBf, 'kmol/m3', '', 'CBf', 'in'),
                  ('feed time', tf, 'h', '', 'tf', 'in'), ('Δt', dt, 'h', 'Euler step', 'dt', 'in'),
                  ('XA at %g h' % tf, 0, '-', '', 'Xtf', 'res'), ('XA at 3 h', 0, '-', '', 'X3', 'res'),
                  ('max r V', 0, 'kmol/h', '', 'rVmax', 'res'), ('max r V, batch (t = 0)', '=k_*2*2/1.5', 'kmol/h', '', 'rVb', 'calc')], fmt='0.0000')
    feed = lambda t: 'IF(%s<tf-1E-9,vf,0)' % t
    r0, r1, L = euler(s, ['t (h)', 'nA (kmol)', 'nB (kmol)', 'V (m3)', 'XA', 'r V (kmol/h)', 'CB (kmol/m3)'], [2, 0, 1],
                      lambda t, y: ['(-k_*%s*%s/%s)' % (y[0], y[1], y[2]), '(%s*CBf-k_*%s*%s/%s)' % (feed(t), y[0], y[1], y[2]), feed(t)], 'dt', n,
                      extra=[lambda r, t, y: '=1-%s/2' % y[0], lambda r, t, y: '=k_*%s*%s/%s' % (y[0], y[1], y[2]), lambda r, t, y: '=%s/%s' % (y[1], y[2])])
    s.ws.cell(pos['Xtf'], 2).value = '=INDEX(E%d:E%d,ROUND(tf/dt,0)+1)' % (r0, r1)
    s.ws.cell(pos['X3'], 2).value = '=INDEX(E%d:E%d,ROUND(3/dt,0)+1)' % (r0, r1)
    s.ws.cell(pos['rVmax'], 2).value = '=MAX(F%d:F%d)' % (r0, r1)
    s.chart(1, [5], r0, r1, 'J4', 'Conversion of A', 't (h)', 'XA', w=12, h=7)
    s.chart(1, [6], r0, r1, 'J20', 'Rate of reaction in the vessel', 't (h)', 'r V (kmol/h)', w=12, h=7)
    # Euler reference in Python
    y = np.array([2.0, 0, 1]); t = 0.0
    for i in range(n):
        y = y + dt * np.array(rhs(t + 1e-12 if False else t, y)); t += dt
    b.check('X3', 1 - y[0] / 2, 2e-3); b.check('Xtf', 1 - sol.sol(tf)[0] / 2, 2e-2)
    s2 = b.sheet('Batch', 'Batch reactor with all the reactants at t = 0', 'CA = CB = CA0/(1 + k CA0 t), CA0 = 2/1.5 kmol/m3.')
    s2.rows([('k', k, 'm3/(kmol h)', '', 'kb', 'in'), ('CA0', '=2/1.5', 'kmol/m3', '', 'CAb', 'calc'),
             ('XA at 1 h', '=1-1/(1+kb*CAb*1)', '-', '', 'Xb1', 'res'), ('XA at 3 h', '=1-1/(1+kb*CAb*3)', '-', '', 'Xb3', 'res'),
             ('r V at t = 0', '=kb*CAb^2*1.5', 'kmol/h', '', 'rVb0', 'res')], fmt='0.000')
    b.check('Xb3', 1 - 1 / (1 + 2 * 4 / 3 * 3))
    return b


semibatch('ex_5_7', 'Example 5.7 - Semibatch reactor', 1.0, [0.05, 0.025]).save()
semibatch('pr_5_10', 'Problem 5.10 - Semibatch reactor with a slower feed', 2.0, [0.05]).save()

# ---------------- Problem 5.2
b = Book(CH, 'pr_5_2', 'Problem 5.2 - CSTR and PFR for Michaelis-Menten kinetics', 'rmax = 0.20 mol/(L min), KM = 4.0 mol/L, CS0 = 10 mol/L, X = 0.9, V̇0 = 5 L/min')
s = b.sheet('Solution', 'Problem 5.2', 'PFR: rmax τ = KM ln(CS0/CS) + (CS0 − CS).')
s.rows([('rmax', 0.2, 'mol/(L min)', '', 'rmax', 'in'), ('KM', 4.0, 'mol/L', '', 'KM', 'in'), ('CS0', 10, 'mol/L', '', 'CS0', 'in'), ('X', 0.9, '-', '', 'X_', 'in'),
        ('V̇0', 5, 'L/min', '', 'v0', 'in'), ('CS out', '=CS0*(1-X_)', 'mol/L', '', 'CS', 'calc'),
        ('τ CSTR', '=(CS0-CS)/(rmax*CS/(KM+CS))', 'min', '', 'tC', 'res', '0.0'), ('V CSTR', '=tC*v0', 'L', '', 'VC', 'res', '0'),
        ('τ PFR', '=(KM*LN(CS0/CS)+(CS0-CS))/rmax', 'min', '', 'tP', 'res', '0.0'), ('V PFR', '=tP*v0', 'L', '', 'VP', 'res', '0')], fmt='0.000')
b.check('VC', 1125); b.check('tP', (4 * np.log(10) + 9) / 0.2); b.save()

# ---------------- Problem 5.3
b = Book(CH, 'pr_5_3', 'Problem 5.3 - Second order with a change of volume in a PFR', '2 A -> R in the gas phase, 50% inert, XA = 0.8 (εA = −0.25)')
s = b.sheet('Solution', 'Problem 5.3', 'Da = ∫ (1 + εX)²/(1 − X)² dX: analytic and trapezoidal rule.')
s.rows([('εA', -0.25, '-', '', 'eps', 'in'), ('XA', 0.8, '-', '', 'X_', 'in'),
        ('Da, analytic', '=2*eps*(1+eps)*LN(1-X_)+eps^2*X_+(1+eps)^2*X_/(1-X_)', '-', '', 'Da', 'res'),
        ('Da without volume change', '=X_/(1-X_)', '-', '', 'Da0', 'res')], fmt='0.0000')
r0, r1 = s.table(['X', '(1 + εX)²/(1 − X)²', '∫'], 81, [lambda i, r: '=%d*X_/80' % i, lambda i, r: '=(1+eps*A%d)^2/(1-A%d)^2' % (r, r),
                 lambda i, r: 0 if i == 0 else '=C%d+(A%d-A%d)*(B%d+B%d)/2' % (r - 1, r, r - 1, r, r - 1)], fmt='0.00000')
s.mark(r1, 3, name='Datrap')
eps = -0.25; X = 0.8
b.check('Da', 2 * eps * (1 + eps) * np.log(1 - X) + eps**2 * X + (1 + eps)**2 * X / (1 - X)); b.check('Datrap', 2.90, 5e-3); b.save()

# ---------------- Problem 5.4
b = Book(CH, 'pr_5_4', 'Problem 5.4 - Reversible second-order reaction in a CSTR and a PFR', 'A + B = R + S, KC = 4, kf CA0 = 0.5 1/min, XA = 0.6',
         [('Solution', 'PFR: trapezoidal rule with three steps (0.05, 0.01, 0.005) and the analytic result')])
s = b.sheet('Solution', 'Problem 5.4', 'r/CA0 = kf CA0 [(1 − X)² − X²/KC]; Xe = √KC/(1 + √KC).')
s.rows([('KC', 4, '-', '', 'KC', 'in'), ('kf CA0', 0.5, '1/min', '', 'a_', 'in'), ('X', 0.6, '-', '', 'X_', 'in'),
        ('Xe', '=SQRT(KC)/(1+SQRT(KC))', '-', '', 'Xe', 'res'), ('τ CSTR', '=X_/(a_*((1-X_)^2-X_^2/KC))', 'min', '', 'tC', 'res'),
        ('τ PFR, analytic', '=(-LN(1-1.5*X_)+LN(1-0.5*X_))/a_', 'min', 'KC = 4: (1 − X)² − X²/4 = (1 − 1.5X)(1 − 0.5X)', 'tPa', 'res')], fmt='0.0000')
for h_, col in ((0.05, 1), (0.01, 5), (0.005, 9)):
    n = int(round(0.6 / h_))
    s.ws.cell(s.r, col, 'step %g' % h_).font = fB
    s.r += 1
    r0, r1 = s.table(['X', '1/rate', 'τ'], n + 1, [lambda i, r, n=n: '=%d*X_/%d' % (i, n), lambda i, r, col=col: '=1/(a_*((1-{0}{1})^2-{0}{1}^2/KC))'.format(get_column_letter(col), r),
                     lambda i, r, col=col: 0 if i == 0 else '={2}{3}+({0}{1}-{0}{3})*({4}{1}+{4}{3})/2'.format(get_column_letter(col), r, get_column_letter(col + 2), r - 1, get_column_letter(col + 1))],
                     col=col, fmt='0.0000')
    s.mark(r1, col + 2, name='tP_%d' % int(h_ * 1000))
    s.r = s.r - (n + 3)
b.check('tC', 17.142857); b.check('tPa', 3.8918203); b.check('tP_50', 3.9802066); b.check('tP_5', 3.8927468); b.save()

# ---------------- Problem 5.9
b = Book(CH, 'pr_5_9', 'Problem 5.9 - PFR with recycle, first order', 'XA = 0.9, R = 1')
s = b.sheet('Solution', 'Problem 5.9', 'k τ = (R + 1) ln[(1 + R(1 − Xf))/((R + 1)(1 − Xf))].')
s.rows([('Xf', 0.9, '-', '', 'Xf', 'in'), ('R', 1, '-', '', 'Rr', 'in'), ('X1 = R Xf/(R + 1)', '=Rr*Xf/(Rr+1)', '-', '', 'X1', 'res'),
        ('k τ', '=(Rr+1)*LN((1+Rr*(1-Xf))/((Rr+1)*(1-Xf)))', '-', '', 'kt', 'res'), ('k τ, PFR', '=LN(1/(1-Xf))', '-', '', None, 'calc'),
        ('k τ, CSTR', '=Xf/(1-Xf)', '-', '', None, 'calc')], fmt='0.000')
b.check('kt', 2 * np.log(1.1 / 0.2)); b.save()
print('chapter 5 done')
