"""Excel workbooks of Chapter 6 (examples 6.1-6.4, problems 6.1-6.10; 6.3, 6.4, 6.10 are derivations/discussions)."""
from ch04_tools import *
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import fsolve, minimize_scalar

CH = 'ch06'


def parallel(fname, title, sub, k1, k2, n2, X, v0=10.0, C0=1.0, dil=None, checks=None):
    """A -> R (r1 = k1 CA), A -> S (r2 = k2 CA^n2): selectivity in CSTR and PFR (trapezoidal rule on CA)"""
    b = Book(CH, fname, title, sub, [('Solution', 'CSTR: Φ = φ(CA,out); PFR: Φ = mean of φ between CA,out and CA0 (trapezoidal rule, 200 intervals)')])
    s = b.sheet('Solution', title, 'φ = r1/(r1 + r2), Eq. (6.16); YR = Φ XA.')
    s.rows([('k1', k1, '', 'A -> R', 'k1', 'in'), ('k2', k2, '', 'A -> S', 'k2', 'in'), ('order of reaction 2', n2, '-', '', 'n2', 'in'),
            ('CA0', C0, 'mol/L', '', 'CA0', 'in'), ('XA', X, '-', '', 'X_', 'in'), ('V̇0', v0, 'L/min', '', 'v0', 'in'), ('CA out', '=CA0*(1-X_)', 'mol/L', '', 'Cf', 'calc'),
            ('Φ CSTR', '=k1*Cf/(k1*Cf+k2*Cf^n2)', '-', '', 'PhiC', 'res'), ('YR CSTR', '=PhiC*X_', '-', '', 'YC', 'res'),
            ('τ CSTR', '=(CA0-Cf)/(k1*Cf+k2*Cf^n2)', 'min', '', 'tC', 'res'), ('V CSTR', '=v0*tC', 'L', '', 'VC', 'calc', '0'),
            ('Φ PFR', 0, '-', '', 'PhiP', 'res'), ('YR PFR', '=PhiP*X_', '-', '', 'YP', 'res'), ('τ PFR', 0, 'min', '', 'tP', 'res'), ('V PFR', '=v0*tP', 'L', '', 'VP', 'calc', '0'),
            ('SR CSTR', '=PhiC/(1-PhiC)', '-', 'overall selectivity, mol R per mol S', 'SelC', 'res'), ('SR PFR', '=PhiP/(1-PhiP)', '-', 'overall selectivity, mol R per mol S', 'SelP', 'res')], fmt='0.0000')
    pos = {k: r for k, r in zip(['PhiP', 'tP'], [s.r - 6, s.r - 4])}
    N = 200
    r0, r1 = s.table(['CA', 'φ', '1/(r1 + r2)', '∫φ dCA', 'τ = ∫dCA/(r1 + r2)'], N + 1, [
        lambda i, r: '=Cf+(CA0-Cf)*%d/%d' % (i, N), lambda i, r: '=k1*A%d/(k1*A%d+k2*A%d^n2)' % (r, r, r), lambda i, r: '=1/(k1*A%d+k2*A%d^n2)' % (r, r),
        lambda i, r: 0 if i == 0 else '=D%d+(A%d-A%d)*(B%d+B%d)/2' % (r - 1, r, r - 1, r, r - 1),
        lambda i, r: 0 if i == 0 else '=E%d+(A%d-A%d)*(C%d+C%d)/2' % (r - 1, r, r - 1, r, r - 1)], fmt='0.00000')
    s.ws.cell(pos['PhiP'], 2).value = '=D%d/(CA0-Cf)' % r1; s.ws.cell(pos['tP'], 2).value = '=E%d' % r1
    s.chart(1, [2], r0, r1, 'G4', 'Instantaneous fractional yield', 'CA (mol/L)', 'φ', w=12, h=7)
    phi = lambda C: k1 * C / (k1 * C + k2 * C**n2); Cf = C0 * (1 - X)
    b.check('PhiP', quad(phi, Cf, C0)[0] / (C0 - Cf), 2e-4); b.check('tP', quad(lambda C: 1 / (k1 * C + k2 * C**n2), Cf, C0)[0], 2e-4); b.check('PhiC', phi(Cf)); b.check('SelC', phi(Cf) / (1 - phi(Cf))); _P = quad(phi, Cf, C0)[0] / (C0 - Cf); b.check('SelP', _P / (1 - _P), 3e-4)
    return b, s


b, s = parallel('ex_6_1', 'Example 6.1 - Parallel reactions: CSTR or PFR?', 'A -> R (k1 = 0.5 1/min), 2 A -> S (r2 = k2 CA², k2 = 0.5 L/(mol min)), XA = 0.90', 0.5, 0.5, 2, 0.9)
s.section('PFR with a diluted feed, CA0 = 0.2 mol/L: change CA0 in the blue cell above to 0.2 (Φ = 0.90)')
b.save()
b, s = parallel('pr_6_9', 'Problem 6.9 - Example 6.1 with a smaller k2', 'k2 = 0.05 L/(mol min)', 0.5, 0.05, 2, 0.9)
b.save()
b, s = parallel('pr_6_2', 'Problem 6.2 - Parallel reactions with orders 1 and 1/2', 'r1 = 0.40 CA (R), r2 = 0.20 CA^0.5 (S), CA0 = 1 mol/L, XA = 0.8 (Figure A4.12)', 0.4, 0.2, 0.5, 0.8)
b.check('YP', 0.47706148, 3e-4); b.check('YC', 0.37770876); b.save()

# ---------------- Example 6.2, Problem 6.8: semibatch with series-parallel reactions (Euler)
k1, k2, CBf, nBt = 2.0, 2.0, 4.0, 2.0


def rhs62(t, y, tf):
    nA, nB, nR, nS, V = y; vf = nBt / CBf / tf if (tf > 0 and t < tf) else 0.0; CA, CB = nA / V, nB / V
    r1, r2 = k1 * CA * CB, k2 * CB**2
    return [-r1 * V, vf * CBf - r1 * V - 2 * r2 * V, r1 * V, r2 * V, vf]


for fname, title in (('ex_6_2', 'Example 6.2 - Semibatch addition of B to improve the yield'), ('pr_6_8', 'Problem 6.8 - Concentration of B in the semibatch of Example 6.2')):
    b = Book(CH, fname, title, 'A + B -> R (r1 = k1 CA CB), 2 B -> S (r2 = k2 CB²), k1 = k2 = 2 m3/(kmol h); 2 kmol A in 1 m3, 2 kmol B (4 kmol/m3) added in tf',
             [('tf = 1 h, 2 h, 4 h', 'explicit Euler, Δt = 0.01 h, up to 8 h'), ('Batch', 'all of B at t = 0 (1.5 m3)')])
    for tf in (1.0, 2.0, 4.0, 0.0):
        nm = 'tf = %g h' % tf if tf else 'Batch'; tag = 'f%d' % tf
        s = b.sheet(nm, title + (' - addition in %g h' % tf if tf else ' - batch'), 'dnA/dt = −r1 V, dnB/dt = vf CBf − r1 V − 2 r2 V, dnR/dt = r1 V, dnS/dt = r2 V, dV/dt = vf.')
        pos = s.rows([('k1', k1, 'm3/(kmol h)', '', 'k1_' + tag, 'in'), ('k2', k2, 'm3/(kmol h)', '', 'k2_' + tag, 'in'), ('CBf', CBf, 'kmol/m3', '', 'CBf_' + tag, 'in'),
                      ('B to add', nBt if tf else 0, 'kmol', '', 'nBt_' + tag, 'in'), ('tf', tf if tf else 1, 'h', 'addition time', 'tf_' + tag, 'in'),
                      ('Δt', 0.01, 'h', '', 'dt_' + tag, 'in'), ('YR at 8 h', 0, '-', 'nR/nA0', 'YR_' + tag, 'res'),
                      ('CB at the end of the addition', 0, 'kmol/m3', '', 'CBe_' + tag, 'res'), ('B converted to S', 0, '-', '2 nS/nB fed', 'BtoS_' + tag, 'res')], fmt='0.0000')
        vf = lambda t, tag=tag: 'IF(%s<tf_%s-1E-9,nBt_%s/CBf_%s/tf_%s,0)' % (t, tag, tag, tag, tag)
        r1e = lambda y, tag=tag: '(k1_%s*%s*%s/%s)' % (tag, y[0], y[1], y[4])
        r2e = lambda y, tag=tag: '(k2_%s*%s^2/%s)' % (tag, y[1], y[4])
        y0 = [2, 0, 0, 0, 1] if tf else [2, 2, 0, 0, 1.5]
        r0, r1, L = euler(s, ['t (h)', 'nA', 'nB', 'nR', 'nS', 'V', 'CB'], y0,
                          lambda t, y: ['(-%s)' % r1e(y), '(%s*CBf_%s-%s-2*%s)' % (vf(t), tag, r1e(y), r2e(y)), r1e(y), r2e(y), vf(t)], 'dt_' + tag, 800,
                          extra=[lambda r, t, y: '=%s/%s' % (y[1], y[4])])
        s.ws.cell(pos['YR_' + tag], 2).value = '=D%d/2' % r1
        s.ws.cell(pos['CBe_' + tag], 2).value = '=INDEX(G%d:G%d,ROUND(tf_%s/dt_%s,0)+1)' % (r0, r1, tag, tag) if tf else '=G%d' % r0
        s.ws.cell(pos['BtoS_' + tag], 2).value = '=2*E%d/2' % r1
        s.chart(1, [7], r0, r1, 'J4', 'CB (kmol/m3)', 't (h)', 'CB', w=12, h=7)
        sol = solve_ivp(rhs62, (0, 8), y0, args=(tf,), max_step=0.005, rtol=1e-10, atol=1e-12)
        b.check('YR_' + tag, sol.y[2, -1] / 2, 1e-2)
    b.save()

# ---------------- Example 6.3, Problem 6.5: series reactions
for fname, title, kk in (('ex_6_3', 'Example 6.3 - Reactions in series A -> R -> S', ((0.20, 0.10),)),
                         ('pr_6_5', 'Problem 6.5 - Series reactions, two pairs of constants', ((0.30, 0.050), (0.2, 0.2)))):
    b = Book(CH, fname, title, 'First order: optimal space time and maximum CR in a PFR, Eq. (6.17), and in a CSTR, Eq. (6.18)')
    s = b.sheet('Solution', title, 'For k1 = k2 the PFR formulas become τ = 1/k1, CR,max = CA0/e.')
    for j, (a1, a2) in enumerate(kk):
        tg = 'c%d' % (j + 1)
        s.section('k1 = %g, k2 = %g 1/min' % (a1, a2))
        s.rows([('k1', a1, '1/min', '', 'k1_' + tg, 'in'), ('k2', a2, '1/min', '', 'k2_' + tg, 'in'),
                ('τ opt, PFR', '=IF(k1_{0}=k2_{0},1/k1_{0},LN(k2_{0}/k1_{0})/(k2_{0}-k1_{0}))'.format(tg), 'min', '', 'tP_' + tg, 'res'),
                ('CR,max/CA0, PFR', '=IF(k1_{0}=k2_{0},EXP(-1),(k1_{0}/k2_{0})^(k2_{0}/(k2_{0}-k1_{0})))'.format(tg), '-', '', 'CRP_' + tg, 'res'),
                ('XA, PFR', '=1-EXP(-k1_{0}*tP_{0})'.format(tg), '-', '', None, 'calc'),
                ('τ opt, CSTR', '=1/SQRT(k1_{0}*k2_{0})'.format(tg), 'min', '', 'tC_' + tg, 'res'),
                ('CR,max/CA0, CSTR', '=1/(SQRT(k2_{0}/k1_{0})+1)^2'.format(tg), '-', '', 'CRC_' + tg, 'res'),
                ('XA, CSTR', '=1-1/(1+k1_{0}*tC_{0})'.format(tg), '-', '', None, 'calc')], fmt='0.0000')
        if a1 != a2:
            b.check('tP_' + tg, np.log(a2 / a1) / (a2 - a1)); b.check('CRP_' + tg, (a1 / a2)**(a2 / (a2 - a1)))
        else:
            b.check('CRP_' + tg, np.exp(-1))
        b.check('CRC_' + tg, 1 / (np.sqrt(a2 / a1) + 1)**2)
    b.save()


# ---------------- Example 6.4, Problem 6.7: series-parallel in PFR and CSTR
def sp(fname, title, kk1, kk2, T):
    f = lambda t, C: [-kk1 * C[0] * C[1], -kk1 * C[0] * C[1] + kk2 * C[2]**2, kk1 * C[0] * C[1] - 2 * kk2 * C[2]**2]
    tt = np.linspace(0, 10, 20001); sol = solve_ivp(f, (0, 10), [1, 1, 0], t_eval=tt, rtol=1e-11, atol=1e-13); i = np.argmax(sol.y[2])

    def cstr(tau):
        F = lambda x: [1 - x[0] - tau * kk1 * x[0] * x[1], 1 - x[1] - tau * (kk1 * x[0] * x[1] - kk2 * x[2]**2), -x[2] + tau * (kk1 * x[0] * x[1] - 2 * kk2 * x[2]**2)]
        return fsolve(F, [0.6, 0.7, 0.2], xtol=1e-12)
    o = minimize_scalar(lambda t: -cstr(t)[2], bounds=(0.1, 5), method='bounded'); c = cstr(o.x)
    b = Book(CH, fname, title, 'A + B -> C (r1 = k1 CA CB), 2 C -> B + D (r2 = k2 CC²), CA0 = CB0 = 1 mol/L, %d K' % T,
             [('PFR', 'explicit Euler in τ (change Δτ to see the error of the method; the book uses 0.1 and 0.05 min)'),
              ('CSTR', 'unknowns ξ1/V, ξ2/V and τ (yellow): Solver maximizes CC with the two balances as constraints (residuals = 0)')])
    s = b.sheet('PFR', title + ' - PFR', 'dCA/dτ = −r1, dCB/dτ = −r1 + r2, dCC/dτ = r1 − 2 r2.')
    pos = s.rows([('k1', kk1, 'L/(mol min)', '', 'k1', 'in'), ('k2', kk2, 'L/(mol min)', '', 'k2', 'in'), ('Δτ', 0.01, 'min', 'Euler step', 'dt', 'in'),
                  ('CC max', 0, 'mol/L', '', 'CCmax', 'res'), ('τ at the maximum', 0, 'min', '', 'tmax', 'res'), ('XA at the maximum', 0, '-', '', 'Xmax', 'res'),
                  ('CC at τ = 1.5 min', 0, 'mol/L', '', 'CCmid', 'calc')], fmt='0.0000')
    r1e = lambda y: '(k1_*%s*%s)' % (y[0], y[1]); r2e = lambda y: '(k2_*%s^2)' % y[2]
    r0, r1, L = euler(s, ['τ (min)', 'CA', 'CB', 'CC', 'CD'], [1, 1, 0], lambda t, y: ['(-%s)' % r1e(y), '(-%s+%s)' % (r1e(y), r2e(y)), '(%s-2*%s)' % (r1e(y), r2e(y))],
                      'dt', 1000, extra=[lambda r, t, y: '=(1-%s-%s)/2' % (y[0], y[2])])
    s.ws.cell(pos['CCmax'], 2).value = '=MAX(D%d:D%d)' % (r0, r1)
    s.ws.cell(pos['tmax'], 2).value = '=INDEX(A%d:A%d,MATCH(CCmax,D%d:D%d,0))' % (r0, r1, r0, r1)
    s.ws.cell(pos['Xmax'], 2).value = '=1-INDEX(B%d:B%d,MATCH(CCmax,D%d:D%d,0))' % (r0, r1, r0, r1)
    s.ws.cell(pos['CCmid'], 2).value = '=INDEX(D%d:D%d,ROUND(1.5/dt,0)+1)' % (r0, r1)
    s.chart(1, [2, 3, 4, 5], r0, r1, 'H4', 'PFR (%d K)' % T, 'τ (min)', 'C (mol/L)', names=['A', 'B', 'C', 'D'])
    b.check('CCmax', sol.y[2, i], 6e-3)   # explicit Euler, Δτ = 0.01 min; b.check('tmax', tt[i], 2e-2)
    s = b.sheet('CSTR', title + ' - CSTR', 'Balances: ξ1 = τ r1, ξ2 = τ r2 with CA = 1 − ξ1, CB = 1 − ξ1 + ξ2, CC = ξ1 − 2 ξ2 (per unit volume).')
    xi1 = 1 - c[0]; xi2 = (xi1 - c[2]) / 2
    pos = s.rows([('k1', kk1, 'L/(mol min)', '', 'k1c', 'in'), ('k2', kk2, 'L/(mol min)', '', 'k2c', 'in'),
                  ('ξ1/V', round(xi1, 10), 'mol/L', 'Solver variable', 'x1', 'goal'), ('ξ2/V', round(xi2, 10), 'mol/L', 'Solver variable', 'x2', 'goal'),
                  ('τ', round(o.x, 10), 'min', 'Solver variable', 'tau', 'goal'), ('CA', '=1-x1', 'mol/L', '', 'CAc', 'calc'), ('CB', '=1-x1+x2', 'mol/L', '', 'CBc', 'calc'),
                  ('CC', '=x1-2*x2', 'mol/L', 'Solver objective (maximize)', 'CCc', 'res'), ('residual 1: ξ1 − τ r1', '=x1-tau*k1c*CAc*CBc', '', 'constraint = 0', 'e1', 'calc', '0.0E+00'),
                  ('residual 2: ξ2 − τ r2', '=x2-tau*k2c*CCc^2', '', 'constraint = 0', 'e2', 'calc', '0.0E+00'), ('XA', '=x1', '-', '', 'XAc', 'res')], fmt='0.0000')
    sh = "'CSTR'!"
    b.solver_model(s.ws, sh + '$B$%d' % pos['CCc'], sh + '$B$%d:$B$%d' % (pos['x1'], pos['tau']), typ=1,
                   cons=[(sh + '$B$%d' % pos['e1'], 2, 0), (sh + '$B$%d' % pos['e2'], 2, 0)])
    b.check('CCc', c[2]); b.check('e1', 0); b.check('e2', 0)
    return b


sp('ex_6_4', 'Example 6.4 - Series-parallel reactions in PFR and CSTR', 0.483, 0.959, 300).save()
sp('pr_6_7', 'Problem 6.7 - Example 6.4 at 330 K', 0.952, 2.90, 330).save()

# ---------------- Problem 6.1
b = Book(CH, 'pr_6_1', 'Problem 6.1 - Conversion, yields and selectivity from the outlet flows', 'A -> R (1), 2 A -> S (2); F_A0 = 10, F_A = 2, F_R = 6, F_S = 1 mol/s')
s = b.sheet('Solution', 'Problem 6.1', 'ξ1 = F_R, ξ2 = F_S; check: F_A0 − F_A = ξ1 + 2 ξ2.')
s.rows([('F_A0', 10, 'mol/s', '', 'FA0', 'in'), ('F_A', 2, 'mol/s', '', 'FA', 'in'), ('F_R', 6, 'mol/s', '', 'FR', 'in'), ('F_S', 1, 'mol/s', '', 'FS', 'in'),
        ('XA', '=(FA0-FA)/FA0', '-', '', 'XA', 'res'), ('ξ1', '=FR', 'mol/s', '', None, 'calc'), ('ξ2', '=FS', 'mol/s', '', None, 'calc'),
        ('check ξ1 + 2 ξ2', '=FR+2*FS', 'mol/s', '= F_A0 − F_A', None, 'calc'), ('YR', '=FR/FA0', '-', '', 'YR', 'res'), ('ΦR', '=FR/(FA0-FA)', '-', 'overall fractional yield', 'PhiR', 'res'), ('SR', '=FR/FS', '-', 'overall selectivity, mol R per mol S', 'SelR', 'res')], fmt='0.000')
b.check('XA', 0.8); b.check('PhiR', 0.75); b.check('SelR', 6.0); b.save()

# ---------------- Problem 6.6
b = Book(CH, 'pr_6_6', 'Problem 6.6 - Two equal CSTRs for reactions in series', 'k1 = 0.2, k2 = 0.1 1/min (Example 6.3): total space time that maximizes CR',
         [('Solution', 'Solver: maximize CR2 changing τ total (yellow)')])
s = b.sheet('Solution', 'Problem 6.6', 'Each tank τ/2: CA1 = 1/(1 + k1 τ/2), CR1 = k1 (τ/2) CA1/(1 + k2 τ/2), ...')
f6 = lambda t: (lambda a: ((0.2 * a / (1 + 0.2 * a) / (1 + 0.1 * a)) + 0.2 * a / (1 + 0.2 * a)**2) / (1 + 0.1 * a))(t / 2)
o = minimize_scalar(lambda t: -f6(t), bounds=(0.1, 50), method='bounded')
pos = s.rows([('k1', 0.2, '1/min', '', 'k1', 'in'), ('k2', 0.1, '1/min', '', 'k2', 'in'), ('τ total', round(o.x, 10), 'min', 'Solver variable', 'tau', 'goal'),
              ('CA1', '=1/(1+k1_*tau/2)', '-', '', 'CA1', 'calc'), ('CR1', '=k1_*tau/2*CA1_/(1+k2_*tau/2)', '-', '', 'CR1', 'calc'),
              ('CA2', '=CA1_/(1+k1_*tau/2)', '-', '', 'CA2', 'calc'), ('CR2', '=(CR1_+k1_*tau/2*CA2_)/(1+k2_*tau/2)', '-', 'Solver objective (maximize)', 'CR2', 'res'),
              ('XA', '=1-CA2_', '-', '', 'XA', 'res'), ('CR,max one CSTR', '=1/(SQRT(k2_/k1_)+1)^2', '-', '', None, 'calc'),
              ('CR,max PFR', '=(k1_/k2_)^(k2_/(k2_-k1_))', '-', '', None, 'calc')], fmt='0.0000')
b.solver_model(s.ws, s.ref(pos['CR2']), s.ref(pos['tau']), typ=1)
b.check('CR2_', 0.40535371); b.check('tau', 7.0241439, 1e-4); b.save()

# ---------------- Problem 6.11: benzene pyrolysis in a PFR, partial conversions (RK4)
b = Book(CH, 'pr_6_11', 'Problem 6.11 - Pyrolysis of benzene in a PFR with partial conversions',
         '2 B <=> D + H (1), B + D <=> T + H (2); 1034 °R, 1 atm, 10 000 lbmol/h of benzene',
         [('PFR', 'RK4 in V with dV = 10 ft3: nB0 dXB1/dV = (-rB)1, nB0 dXB2/dV = (-rB)2, Eq. (6.6); eps = 0, total flow = nB0')])
s = b.sheet('PFR', 'Problem 6.11 - Partial conversions along the PFR', 'pB = P(1 - XB1 - XB2), pD = P(XB1/2 - XB2), pT = P XB2, pH = P(XB1/2 + XB2).')
pos = s.rows([('T', 1034, '°R', '', 'Tr', 'in'), ('P', 1, 'atm', '', 'Pt', 'in'), ('nB0', 10000, 'lbmol/h', '', 'Fbz', 'in'),
              ('K1', 0.312, '-', '', 'Kone', 'in'), ('K2', 0.480, '-', '', 'Ktwo', 'in'),
              ('f1', '=14.96E6*EXP(-15200/Tr)', 'lbmol/(h ft3 atm2)', 'f10 exp(-15200/T), T in °R', 'fone', 'calc'),
              ('f2', '=8.67E6*EXP(-15200/Tr)', 'lbmol/(h ft3 atm2)', '', 'ftwo', 'calc'), ('dV', 10, 'ft3', 'RK4 step', 'dVb', 'in')], fmt='0.000')
def rhs(t, y):
    x1, x2 = y
    return ['(fone*Pt^2*((1-%s-%s)^2-(%s/2-%s)*(%s/2+%s)/Kone)/Fbz)' % (x1, x2, x1, x2, x1, x2),
            '(ftwo*Pt^2*((%s/2-%s)*(1-%s-%s)-%s*(%s/2+%s)/Ktwo)/Fbz)' % (x1, x2, x1, x2, x2, x1, x2)]
res0 = s.r; s.r += 12
r0, r1, L = rk4cols(s, ['V (ft3)', 'XB1', 'XB2', 'XB', 'yB', 'yD', 'yT', 'yH'], [0, 0], rhs, 'dVb', 1000,
                    extra=[lambda r, t, y: '=%s+%s' % (y[0], y[1]), lambda r, t, y: '=1-%s-%s' % (y[0], y[1]),
                           lambda r, t, y: '=%s/2-%s' % (y[0], y[1]), lambda r, t, y: '=%s' % y[1], lambda r, t, y: '=%s/2+%s' % (y[0], y[1])])
keep = s.r; s.r = res0
rng = lambda c: '%s%d:%s%d' % (c, r0, c, r1)
s.section('Results')
s.rows([('XB1 at 1000 ft3', '=B%d' % (r0 + 100), '-', '', 'XoneA', 'res'), ('XB2 at 1000 ft3', '=C%d' % (r0 + 100), '-', '', 'XtwoA', 'res'),
        ('XB1 at 10 000 ft3', '=B%d' % r1, '-', 'practically at equilibrium', 'XoneB', 'res'), ('XB2 at 10 000 ft3', '=C%d' % r1, '-', '', 'XtwoB', 'res'),
        ('V for XB = 0.5', '=INDEX(%s,MATCH(0.5,%s,1))' % (rng('A'), rng('D')), 'ft3', 'within one step', 'Vhalf', 'res'),
        ('yD maximum', '=MAX(%s)' % rng('F'), '-', '', 'yDmax', 'res'),
        ('V at the maximum of yD', '=INDEX(%s,MATCH(yDmax,%s,0))' % (rng('A'), rng('F')), 'ft3', '', 'VDmax', 'res')], head=False, fmt='0.000')
s.r = keep
s.chart(1, [2, 3, 6], r0, r1, 'K4', 'Partial conversions and diphenyl along the PFR', 'V (ft3)', 'XB1, XB2, yD', names=['XB1', 'XB2', 'yD'])
b.check('XoneA', 0.35360, 2e-4); b.check('XtwoA', 0.02404, 2e-3); b.check('XoneB', 0.49611, 2e-4); b.check('XtwoB', 0.09069, 2e-3)
b.check('Vhalf', 1910, 0.01); b.check('yDmax', 0.17877, 1e-3); b.check('VDmax', 2290, 0.01)
b.save()
print('chapter 6 done')
