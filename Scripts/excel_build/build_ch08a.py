"""Excel workbooks of case studies 8.2 and 8.3."""
import os, sys
from ch04_tools import *
import numpy as np
sys.path.insert(0, os.path.join(ROOT, 'ch08', 'examples'))
import warnings; warnings.filterwarnings('ignore')

CH = 'ch08'

# ---------------- Case 8.2: autocatalytic reaction (biomass)
import case_8_2 as C2
E = C2.out
b = Book(CH, 'case_8_2', 'Case study 8.2 - Autocatalytic reaction: CSTR and PFR with recycle',
         'Biomass growth, Monod kinetics in the high-Ks limit: r = k CA CR, k = μmax/(Y Ks); S0 = 50 g/m3, Y = 0.5, Xf = 0.95, V̇0 = 100 m3/h',
         [('Data', 'kinetic constant, feed, CSTR and washout'), ('Recycle', 'PFR with recycle: τ(R) from the analytic integral; Solver minimizes τ changing R (yellow)'),
          ('Levenspiel', '1/(−rA) against XA, with the CSTR rectangle and the recycle construction')])
s = b.sheet('Data', 'Case 8.2 - data, CSTR and washout', 'CA = biomass-equivalent of the substrate: CA0 = Y S0; XA = conversion of the substrate.')
s.rows([('μmax', 0.25, '1/h', '', 'mumax', 'in'), ('Ks', 200, 'g/m3', '', 'Ks', 'in'), ('Y', 0.5, 'g/g', '', 'Yld', 'in'), ('S0', 50, 'g/m3', '', 'S0', 'in'),
        ('Xf', 0.95, '-', '', 'Xf', 'in'), ('V̇0', 100, 'm3/h', '', 'v0', 'in'),
        ('k = μmax/(Y Ks)', '=mumax/(Yld*Ks)', 'm3/(g h)', '', 'k_', 'res', '0.0000'), ('CA0 = Y S0', '=Yld*S0', 'g/m3', '', 'CA0', 'calc'),
        ('a = k CA0', '=k_*CA0', '1/h', '', 'a_', 'calc'), ('τ CSTR = 1/(a (1 − Xf))', '=1/(a_*(1-Xf))', 'h', '', 'tauC', 'res', '0.0'),
        ('V CSTR', '=v0*tauC', 'm3', '', 'VC', 'res', '0'), ('τ washout = 1/a', '=1/a_', 'h', 'below this τ the CSTR washes out', 'tauW', 'res', '0.0'),
        ('error of the high-Ks limit at S0', '=1-Ks/(Ks+S0)', '-', '', 'merr', 'calc', '0%')], fmt='0.000')
b.check('tauC', E['tauC']); b.check('VC', E['VC'])
s = b.sheet('Recycle', 'Case 8.2 - PFR with recycle', 'τ(R) = (R + 1)/a [ln(Xf/(1 − Xf)) − ln(X1/(1 − X1))], X1 = R Xf/(R + 1).')
pos = s.rows([('R', round(E['Ro'], 9), '-', 'Solver variable', 'Rr', 'goal'), ('X1', '=Rr*Xf/(Rr+1)', '-', '', 'X1', 'calc'),
              ('τ', '=(Rr+1)/a_*(LN(Xf/(1-Xf))-LN(X1_/(1-X1_)))', 'h', 'Solver objective (minimize)', 'tauR', 'res', '0.00'), ('V', '=v0*tauR', 'm3', '', 'VR', 'res', '0'),
              ('1/(−rA) at the inlet', '=1/(k_*CA0^2*X1_*(1-X1_))', 'm3 h/g', 'equal to the mean at the optimum', None, 'calc'),
              ('τ with R = 1', '=2/a_*(LN(Xf/(1-Xf))-LN(Xf/2/(1-Xf/2)))', 'h', '', 'tau1', 'res', '0.00'),
              ('CSTR to X = 0.5 + PFR', '=1/(a_*0.5)+LN(Xf/(1-Xf))/a_', 'h', 'for comparison', 'tcomb', 'res', '0.00')], fmt='0.0000')
b.solver_model(s.ws, s.ref(pos['tauR']), s.ref(pos['Rr']), cons=[(s.ref(pos['Rr']), 3, 0.001)])
r0, r1 = s.table(['R', 'X1', 'τ (h)'], 31, [lambda i, r: '=10^(-2+%d/10)' % i, lambda i, r: '=A%d*Xf/(A%d+1)' % (r, r),
                 lambda i, r: '=(A{0}+1)/a_*(LN(Xf/(1-Xf))-LN(B{0}/(1-B{0})))'.format(r)], fmt='0.000')
s.chart(1, [3], r0, r1, 'F4', 'Figure 8.5: τ against R', 'R', 'τ (h)', log='x', w=12, h=7)
b.check('tauR', E['tauo']); b.check('tau1', E['tau1']); b.check('tcomb', E['tcomb'])
s = b.sheet('Levenspiel', 'Levenspiel plot', '')
r0, r1 = s.table(['XA', '1/(−rA) (m3 h/g)'], 99, [lambda i, r: 0.01 * (i + 0.5) if False else round(0.01 * (i + 1), 2) - 0.005, lambda i, r: '=1/(k_*CA0^2*A%d*(1-A%d))' % (r, r)], fmt='0.000')
s.chart(1, [2], r0, r1, 'D4', 'Figure 8.3 (a)', 'XA', '1/(−rA)', w=12, h=7, ymin=0, ymax=16)
b.save()

# ---------------- Case 8.3: chlorination of propylene
import case_8_3 as C3
b = Book(CH, 'case_8_3', 'Case study 8.3 - Chlorination of propylene: PFR and CSTR, adiabatic and cooled',
         'Cl2 + C3H6 -> C3H5Cl + HCl (1), Cl2 + C3H6 -> C3H6Cl2 (2); 2 bar, feed at 473 K with C3H6/Cl2 = 3',
         [('Data', 'kinetics, feed, heat capacities; T from the enthalpy balance with ΔHr at T0 and constant cp'),
          ('PFR adiabatic, PFR cooled', 'RK4 in z (Δz = 0.02 m), unknowns X1, X2 and the heat removed Q; the stage slopes are in the columns on the right'),
          ('CSTR', 'unknowns X1, X2, T (yellow): Solver with the three balances as constraints, spherical vessel of the same volume as the tube'),
          ('CSTR for X = 0.90', 'unknowns V, X1, T (yellow) for a given conversion of chlorine')])
s = b.sheet('Data', 'Case 8.3 - data', '')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('P', 2.0, 'bar', '', 'P_', 'in'),
        ('k10', 8.936e5, 'mol/(m3 s bar²)', '', 'k10', 'in'), ('E1', 63266, 'J/mol', '', 'E1_', 'in'), ('k20', 50.752, 'mol/(m3 s bar²)', '', 'k20', 'in'), ('E2', 15956, 'J/mol', '', 'E2_', 'in'),
        ('ΔH1', -111790, 'J/mol', 'substitution', 'dH1', 'in'), ('ΔH2', -184220, 'J/mol', 'addition', 'dH2', 'in'),
        ('nA0 (Cl2)', 2.144e-2, 'mol/s', '', 'nA0', 'in'), ('nB0 (C3H6)', '=3*nA0', 'mol/s', '', 'nB0', 'calc'), ('n0', '=nA0+nB0', 'mol/s', '', 'n0', 'calc'),
        ('cp Cl2', 36.0, 'J/(mol K)', '', 'cpA', 'in'), ('cp C3H6', 105.9, 'J/(mol K)', '', 'cpB', 'in'), ('cp HCl', 30.1, 'J/(mol K)', '', 'cpC', 'in'),
        ('cp C3H5Cl', 117.2, 'J/(mol K)', '', 'cpD', 'in'), ('cp C3H6Cl2', 128.5, 'J/(mol K)', '', 'cpE', 'in'),
        ('T0 = Tw', 473.15, 'K', '', 'T0', 'in'), ('D', 0.0508, 'm', 'tube diameter', 'Dt', 'in'), ('U', 28.38, 'W/(m2 K)', '', 'U_', 'in'), ('L', 20, 'm', '', 'Lt', 'in'),
        ('S', '=PI()*Dt^2/4', 'm2', '', 'S_', 'calc', '0.000000'), ('a = 4/D', '=4/Dt', '1/m', '', 'av', 'calc'), ('V of the tube', '=S_*Lt', 'm3', '', 'Vt', 'res', '0.00000')], fmt='0.0000')


def ncp(X1, X2):
    return '(nA0*(1-{1}-{2})*cpA+(nB0-nA0*({1}+{2}))*cpB+nA0*{1}*(cpC+cpD)+nA0*{2}*cpE)'.replace('{1}', X1).replace('{2}', X2)


def Tof(Q, X1, X2):
    return '(T0+(nA0*%s*(-dH1)+nA0*%s*(-dH2)+%s)/%s)' % (X1, X2, Q, ncp(X1, X2))


def rates(T, X1, X2):
    n = '(n0-nA0*%s)' % X2; yA = '(nA0*(1-%s-%s)/%s)' % (X1, X2, n); yB = '((nB0-nA0*(%s+%s))/%s)' % (X1, X2, n)
    return ('(k10*EXP(-E1_/(R_gas*%s))*P_^2*%s*%s)' % (T, yA, yB), '(k20*EXP(-E2_/(R_gas*%s))*P_^2*%s*%s)' % (T, yA, yB))


for lab, cool in (('adiabatic', 0), ('cooled', 1)):
    s = b.sheet('PFR %s' % lab, 'Case 8.3 - PFR, %s' % lab, 'dX1/dz = r1 S/nA0, dX2/dz = r2 S/nA0, dQ/dz = U a (Tw − T) S (cooled only).')
    tg = lab[:2]
    pos = s.rows([('cooling (1 = yes)', cool, '-', '', 'cool_' + tg, 'in'), ('Δz', 0.02, 'm', '', 'dz_' + tg, 'in'),
                  ('X1 out', 0, '-', '', 'X1o_' + tg, 'res'), ('X2 out', 0, '-', '', 'X2o_' + tg, 'res'), ('T out', 0, 'K', '', 'To_' + tg, 'res', '0.0'),
                  ('T max', 0, 'K', '', 'Tm_' + tg, 'res', '0.0'), ('Φ out = X1/(X1 + X2)', '=X1o_{0}/(X1o_{0}+X2o_{0})'.format(tg), '-', '', 'Phi_' + tg, 'res'),
                  ('z for X = 0.90', 0, 'm', '', 'z90_' + tg, 'res', '0.00')], fmt='0.0000')

    def rhs(t, y, tg=tg):
        T = Tof(y[2], y[0], y[1]); r1, r2 = rates(T, y[0], y[1])
        return ['(%s*S_/nA0)' % r1, '(%s*S_/nA0)' % r2, '(cool_%s*U_*av*(T0-%s)*S_)' % (tg, T)]
    r0, r1, L = rk4cols(s, ['z (m)', 'X1', 'X2', 'Q (W)', 'T (K)', 'X = X1 + X2', 'V (L)'], [0, 0, 0], rhs, 'dz_' + tg, 1000,
                        extra=[lambda r, t, y: '=' + Tof(y[2], y[0], y[1]), lambda r, t, y: '=%s+%s' % (y[0], y[1]), lambda r, t, y: '=S_*%s*1000' % t])
    s.ws.cell(pos['X1o_' + tg], 2).value = '=B%d' % r1; s.ws.cell(pos['X2o_' + tg], 2).value = '=C%d' % r1
    s.ws.cell(pos['To_' + tg], 2).value = '=E%d' % r1; s.ws.cell(pos['Tm_' + tg], 2).value = '=MAX(E%d:E%d)' % (r0, r1)
    s.ws.cell(pos['z90_' + tg], 2).value = '=IF(MAX(F%d:F%d)<0.9,"not reached",INDEX(A%d:A%d,MATCH(0.9,F%d:F%d,1)+1))' % (r0, r1, r0, r1, r0, r1)
    s.chart(1, [5], r0, r1, 'S4', 'Temperature', 'z (m)', 'T (K)', w=12, h=7)
    s.chart(1, [2, 3], r0, r1, 'S20', 'Partial conversions of Cl2', 'z (m)', 'X', names=['X1', 'X2'], w=12, h=7)
    z, X1, X2, T = C3.pfr(bool(cool))
    b.check('X1o_' + tg, X1[-1], 3e-3); b.check('X2o_' + tg, X2[-1], 3e-3); b.check('Tm_' + tg, T.max(), 1e-3)

VP = C3.S * 20
s = b.sheet('CSTR', 'Case 8.3 - CSTR of the same volume (sphere)', 'Solver: minimize 0 (or any cell) with the residuals = 0 as constraints, changing the yellow cells; '
            'or use the residual sum of squares as the objective.')
for j, (lab, cool) in enumerate((('adiabatic', 0), ('cooled', 1))):
    tg = lab[:2]; sol = C3.cstr_all(VP, bool(cool))[-1]
    s.section('CSTR %s' % lab)
    pos = s.rows([('V', '=Vt', 'm3', 'same as the tube', 'Vc_' + tg, 'calc', '0.00000'), ('cooling', cool, '-', '', 'cc_' + tg, 'in'),
                  ('X1', round(sol[0], 10), '-', 'Solver variable', 'cX1_' + tg, 'goal'), ('X2', round(sol[1], 10), '-', 'Solver variable', 'cX2_' + tg, 'goal'),
                  ('T', round(sol[2], 8), 'K', 'Solver variable', 'cT_' + tg, 'goal'),
                  ('area of the sphere', '=(36*PI())^(1/3)*Vc_%s^(2/3)' % tg, 'm2', '', 'As_' + tg, 'calc'),
                  ('residual X1', '=cX1_{0}-{1}*Vc_{0}/nA0'.format(tg, rates('cT_' + tg, 'cX1_' + tg, 'cX2_' + tg)[0]), '-', '= 0', 'e1_' + tg, 'calc', '0.0E+00'),
                  ('residual X2', '=cX2_{0}-{1}*Vc_{0}/nA0'.format(tg, rates('cT_' + tg, 'cX1_' + tg, 'cX2_' + tg)[1]), '-', '= 0', 'e2_' + tg, 'calc', '0.0E+00'),
                  ('residual T', '=cT_{0}-{1}'.format(tg, Tof('cc_{0}*U_*As_{0}*(T0-cT_{0})'.format(tg), 'cX1_' + tg, 'cX2_' + tg)), 'K', '= 0', 'e3_' + tg, 'calc', '0.0E+00'),
                  ('X = X1 + X2', '=cX1_{0}+cX2_{0}'.format(tg), '-', '', 'cX_' + tg, 'res'), ('Φ', '=cX1_{0}/(cX1_{0}+cX2_{0})'.format(tg), '-', '', 'cPhi_' + tg, 'res')], fmt='0.0000')
    for e in ('e1_', 'e2_', 'e3_'): b.check(e + tg, 0)
s = b.sheet('CSTR for X = 0.90', 'Case 8.3 - CSTR volume for 90% conversion of Cl2', 'Unknowns V, X1, T (yellow), X2 = 0.90 − X1.')
for lab, cool in (('adiabatic', 0), ('cooled', 1)):
    tg = 'v' + lab[:2]; V_, X1_, T_ = C3.cstr_V_for_X(0.90, bool(cool))
    s.section('CSTR %s' % lab)
    X2e = '(0.9-X1_%s)' % tg
    pos = s.rows([('cooling', cool, '-', '', 'cc_' + tg, 'in'), ('V', round(V_, 10), 'm3', 'Solver variable', 'V_' + tg, 'goal'),
                  ('X1', round(X1_, 10), '-', 'Solver variable', 'X1_' + tg, 'goal'), ('T', round(T_, 8), 'K', 'Solver variable', 'T_' + tg, 'goal'),
                  ('area', '=(36*PI())^(1/3)*V_%s^(2/3)' % tg, 'm2', '', 'A_' + tg, 'calc'),
                  ('residual X1', '=X1_{0}-{1}*V_{0}/nA0'.format(tg, rates('T_' + tg, 'X1_' + tg, X2e)[0]), '-', '= 0', 'f1_' + tg, 'calc', '0.0E+00'),
                  ('residual X2', '={2}-{1}*V_{0}/nA0'.format(tg, rates('T_' + tg, 'X1_' + tg, X2e)[1], X2e), '-', '= 0', 'f2_' + tg, 'calc', '0.0E+00'),
                  ('residual T', '=T_{0}-{1}'.format(tg, Tof('cc_{0}*U_*A_{0}*(T0-T_{0})'.format(tg), 'X1_' + tg, X2e)), 'K', '= 0', 'f3_' + tg, 'calc', '0.0E+00'),
                  ('V', '=V_%s*1000' % tg, 'L', '', 'VL_' + tg, 'res', '0.0'), ('Φ', '=X1_%s/0.9' % tg, '-', '', None, 'res')], fmt='0.0000')
    for e in ('f1_', 'f2_', 'f3_'): b.check(e + tg, 0)
b.save()
print('cases 8.2, 8.3 done')
