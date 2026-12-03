"""Excel workbook of case study 8.5 (SO2 oxidation)."""
import os, sys
from xl_thermo import *
import numpy as np
sys.path.insert(0, os.path.join(ROOT, 'ch08', 'examples'))
import warnings; warnings.filterwarnings('ignore')
from _thermo85 import DATA, SP
import _base85 as B85

CH = 'ch08'
REF = dict(pfr_ad=(724.4736904809643, 20.80056627977424), cstr70=(677.4142891981944, 31.18277684363715, 843.4779176343659),
           cstr95=(497.75376188007255, 1548.6102810870686, 731.87483105406), beds=[(737.4464814583184, 0.6517881834670731), (759.3072013510782, 0.8710168248476264),
                                                                                  (732.5237719961856, 0.95)], bedsV=99.3270792539459,
           jacket=(829.5948276260459, 741.7421869428315, 5116.83160245713, 81.56598785982216))
b = Book(CH, 'case_8_5', 'Case study 8.5 - Oxidation of SO2: adiabatic beds, CSTR, cooled PFR',
         'SO2 + 1/2 O2 = SO3, feed 8% SO2, 13% O2, 79% N2, 1475 mol/s, 1 bar; illustrative kinetics r = k (C_SO2 − C_SO3/K′)',
         [('Thermo', 'Appendix A1 data'), ('Data', 'feed, kinetics, catalyst limits'),
          ('Rate and equilibrium', 'XAe(T) by three fixed-point iterations, X/(1 − X) = K′(T, X); rate against T at constant conversion (Figure 8.10a)'),
          ('Adiabatic PFR', 'X = 0.70: adiabatic bed integrated in the extent, dT/dξ = −ΔHr/Σ ni cp,i by explicit Euler and V = ∫dξ/r by the trapezoidal rule (100 steps); Solver: best inlet temperature'),
          ('Adiabatic CSTR', 'X = 0.70 and 0.95: T from the enthalpy balance (Goal Seek / Solver), V = ξ/r; Solver: best inlet temperature'),
          ('Three beds', 'X = 0.95 with interstage cooling: Solver minimizes the total volume changing the 3 inlet temperatures and the 2 intermediate conversions, T ≤ 890 K'),
          ('Cooled PFR', 'jacketed tube, Euler in V with 400 steps: Solver minimizes V changing T0, Tc, Ua and V, with X = 0.95 and T ≤ 890 K')])
th = Thermo(b, DATA, SP)
s = b.sheet('Data', 'Case 8.5 - data', '')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('p0', 1e5, 'Pa', '', 'p0', 'in'), ('P', 1e5, 'Pa', '', 'P_', 'in'), ('n total fed', 1475, 'mol/s', '', 'nT0', 'in'),
        ('y SO2', 0.08, '-', '', 'ySO2', 'in'), ('y O2', 0.13, '-', '', 'yO2', 'in'), ('y N2', 0.79, '-', '', 'yN2', 'in'), ('a = n SO2 fed', '=nT0*ySO2', 'mol/s', '', 'a_', 'calc'),
        ('E', 90e3, 'J/mol', '', 'Eact', 'in'), ('Tref', 700, 'K', '', 'Tref', 'in'), ('k at Tref', 1.0, '1/s', 'per unit bed volume', 'kref', 'in'),
        ('Tmax (catalyst)', 890, 'K', '', 'Tmx', 'in'), ('Tmin (catalyst)', 680, 'K', '', 'Tmn', 'in')], fmt='0.0000')

nu = [-1, -0.5, 1, 0]
nexp = {'SO2': lambda x: '(nT0*ySO2-%s)' % x, 'O2': lambda x: '(nT0*yO2-0.5*%s)' % x, 'SO3': lambda x: x, 'N2': lambda x: '(nT0*yN2)'}
ntot = lambda x: '(nT0-0.5*%s)' % x
Kp = lambda x, T: '(%s*SQRT(%s/%s*P_/p0))' % (th.K(nu, T, 'R_gas'), nexp['O2'](x), ntot(x))
kT = lambda T: '(kref*EXP(-Eact/R_gas*(1/%s-1/Tref)))' % T
rate = lambda x, T, Kc: '(%s*(%s/%s*P_/(R_gas*%s)-%s/%s*P_/(R_gas*%s)/%s))' % (kT(T), nexp['SO2'](x), ntot(x), T, nexp['SO3'](x), ntot(x), T, Kc)
ncp = lambda x, T: '(' + '+'.join('%s*%s' % (nexp[sp](x), th.cp(sp, T)) for sp in SP) + ')'
Hf = lambda x, T: '(' + '+'.join('%s*%s' % (nexp[sp](x), th.H(sp, T)) for sp in SP) + ')'

# ---- rate and equilibrium
s = b.sheet('Rate and equilibrium', 'Equilibrium conversion and rate', 'K′ = K(T) (y_O2 P/p0)^0.5; equilibrium: X/(1 − X) = K′ (y_O2 depends on X: three iterations from X = 1).')
heads = ['T (K)', 'K(T)', 'X it. 1', 'X it. 2', 'XAe', 'r at X = 0.3', 'r at X = 0.5', 'r at X = 0.7', 'r at X = 0.9']
s.header(heads); r0 = s.r
for i in range(37):
    r = r0 + i; T = 'A%d' % r
    Kc = lambda X: '(B%d*SQRT((yO2-0.5*ySO2*%s)/(1-0.5*ySO2*%s)*P_/p0))' % (r, X, X)
    row = [640 + 10 * i, '=' + th.K(nu, T, 'R_gas'), '=%s/(1+%s)' % (Kc('1'), Kc('1')), '=%s/(1+%s)' % (Kc('C%d' % r), Kc('C%d' % r)), '=%s/(1+%s)' % (Kc('D%d' % r), Kc('D%d' % r))]
    for X in (0.3, 0.5, 0.7, 0.9):
        x = '(%g*a_)' % X
        row.append('=MAX(0,%s)' % rate(x, T, '(B%d*SQRT(%s/%s*P_/p0))' % (r, nexp['O2'](x), ntot(x))))
    for j, v in enumerate(row):
        c = s.ws.cell(r, 1 + j, v); c.number_format = '0.0000' if j else '0'; c.border = BOX
r1 = r0 + 36
s.chart(1, [6, 7, 8, 9], r0, r1, 'K4', 'Figure 8.10 (a): rate at constant conversion', 'T (K)', 'r (mol/(m3 s))', names=['X = 0.3', 'X = 0.5', 'X = 0.7', 'X = 0.9'], log='y', ymin=0.01, ymax=1000)
s.chart(1, [5], r0, r1, 'K21', 'Equilibrium conversion', 'T (K)', 'XAe', w=12, h=7)
b.check("'Rate and equilibrium'!B%d" % (r0 + 6), B85.K(700.0)); b.check("'Rate and equilibrium'!E%d" % (r0 + 6), B85.xi_eq(700.0) / B85.a, 1e-4)
b.check("'Rate and equilibrium'!E%d" % (r0 + 26), B85.xi_eq(900.0) / B85.a, 1e-3)


def bed(s, col, Tin, x_in, x_out, N, tagn, label):
    """T by explicit Euler, V = ∫dξ/r by the trapezoidal rule; columns ξ, V, T, K, K′, r, ΔHr, Σ ni cp,i; returns (first, last row, letters)"""
    L = [get_column_letter(col + j) for j in range(8)]
    s.ws.cell(s.r, col, label).font = fB; s.r += 1
    s.header(['ξ (mol/s)', 'V (m3)', 'T (K)', 'K', 'K′', 'r (mol/(m3 s))', 'ΔHr (J/mol)', 'Σ ni cp,i (W/K)'], col=col)
    r0 = s.r
    for i in range(N + 1):
        r = r0 + i; p = r - 1
        x, T = '%s%d' % (L[0], r), '%s%d' % (L[2], r)
        if i == 0:
            row = ['=%s' % x_in, 0, '=%s' % Tin]
        else:
            row = ['=%s%d+(%s-%s)/%d' % (L[0], p, x_out, x_in, N), '=%s%d+(%s-%s)/%d*(1/%s%d+1/%s%d)/2' % (L[1], p, x_out, x_in, N, L[5], p, L[5], r),
                   '=%s%d+(%s-%s)/%d*(-%s%d)/%s%d' % (L[2], p, x_out, x_in, N, L[6], p, L[7], p)]
        row += ['=' + th.K(nu, T, 'R_gas'), '=%s%d*SQRT(%s/%s*P_/p0)' % (L[3], r, nexp['O2'](x), ntot(x)), '=' + rate(x, T, '%s%d' % (L[4], r)),
                '=' + th.dH(nu, T), '=' + ncp(x, T)]
        for j, v in enumerate(row):
            c = s.ws.cell(r, col + j, v); c.number_format = '0.0000' if j < 3 else '0.000E+00'; c.border = BOX
    s.r = r0 + N + 2
    return r0, r0 + N, L


# ---- adiabatic PFR, X = 0.70
s = b.sheet('Adiabatic PFR', 'Adiabatic PFR for X = 0.70', 'Solver: minimize V (pink) changing T in (yellow), T in ≥ 680 K.')
pos = s.rows([('X', 0.70, '-', '', 'Xp', 'in'), ('T in', round(REF['pfr_ad'][0], 6), 'K', 'Solver variable', 'Tinp', 'goal'), ('V', 0, 'm3', 'Solver objective', 'Vp', 'res'),
              ('T out', 0, 'K', '', 'Toutp', 'res')], fmt='0.000')
r0, r1, L = bed(s, 1, 'Tinp', '0', 'Xp*a_', 100, 'p', '100 steps in ξ')
s.ws.cell(pos['Vp'], 2).value = '=B%d' % r1; s.ws.cell(pos['Toutp'], 2).value = '=C%d' % r1
b.solver_model(s.ws, s.ref(pos['Vp']), s.ref(pos['Tinp']), cons=[(s.ref(pos['Tinp']), 3, 680)])
b.check('Vp', REF['pfr_ad'][1], 1e-2)   # trapezoidal rule, 100 steps: +0.45%

# ---- adiabatic CSTR
s = b.sheet('Adiabatic CSTR', 'Adiabatic CSTR for X = 0.70 and X = 0.95', 'T from Σ ni Hi(T) = Σ ni0 Hi(T in); V = ξ/r(ξ, T). Solver: minimize V changing T in and T, with the enthalpy residual = 0.')
for lab, X, (Ti, V, T) in (('X = 0.70', 0.70, REF['cstr70']), ('X = 0.95', 0.95, REF['cstr95'])):
    tg = 'c%d' % int(X * 100)
    s.section('CSTR, ' + lab)
    x = '(%g*a_)' % X
    pos = s.rows([('T in', round(Ti, 6), 'K', 'Solver variable', 'Ti_' + tg, 'goal'), ('T', round(T, 6), 'K', 'Solver variable', 'T_' + tg, 'goal'),
                  ('enthalpy residual', '=(%s-%s)/1E4' % (Hf(x, 'T_' + tg), Hf('0', 'Ti_' + tg)), '-', '= 0', 'eH_' + tg, 'calc', '0.0E+00'),
                  ('K′', '=%s' % Kp(x, 'T_' + tg), '-', '', 'Kp_' + tg, 'calc'), ('r', '=' + rate(x, 'T_' + tg, 'Kp_' + tg), 'mol/(m3 s)', '', 'r_' + tg, 'calc'),
                  ('V = ξ/r', '=%s/r_%s' % (x, tg), 'm3', 'Solver objective', 'V_' + tg, 'res')], fmt='0.0000')
    b.solver_model(s.ws, s.ref(pos['V_' + tg]), "'Adiabatic CSTR'!$B$%d:$B$%d" % (pos['Ti_' + tg], pos['T_' + tg]), cons=[(s.ref(pos['eH_' + tg]), 2, 0)])
    b.check('eH_' + tg, 0, 1e-4); b.check('V_' + tg, V, 2e-3)

# ---- three beds
s = b.sheet('Three beds', 'Three adiabatic beds with interstage cooling, X = 0.95', 'Solver: minimize the total V changing the yellow cells, constraints T out ≤ 890 K.')
rows = [('T in, bed %d' % (j + 1), round(REF['beds'][j][0], 6), 'K', 'Solver variable', 'Tb%d' % (j + 1), 'goal') for j in range(3)]
rows += [('X out, bed 1', round(REF['beds'][0][1], 8), '-', 'Solver variable', 'Xb1', 'goal'), ('X out, bed 2', round(REF['beds'][1][1], 8), '-', 'Solver variable', 'Xb2', 'goal'),
         ('X out, bed 3', 0.95, '-', '', 'Xb3', 'in'), ('total V', 0, 'm3', 'Solver objective', 'Vbeds', 'res')]
pos = s.rows(rows, fmt='0.0000')
lims = ['0', 'Xb1_*a_', 'Xb2_*a_', 'Xb3_*a_']; ends = []; touts = []
top = s.r
for j in range(3):
    s.r = top
    r0, r1, L = bed(s, 1 + 9 * j, 'Tb%d_' % (j + 1), lims[j], lims[j + 1], 100, 'b%d' % j, 'bed %d' % (j + 1))
    ends.append('%s%d' % (L[1], r1)); touts.append("'Three beds'!$%s$%d" % (L[2], r1))
s.ws.cell(pos['Vbeds'], 2).value = '=' + '+'.join(ends)
b.solver_model(s.ws, s.ref(pos['Vbeds']), "'Three beds'!$B$%d:$B$%d" % (pos['Tb1'], pos['Xb2']), cons=[(t, 1, 890) for t in touts])
b.check('Vbeds', REF['bedsV'], 3e-3)


# ---- cooled PFR
def jac_ref(T0, Tc, Ua, V, N=400):
    h = V / N; x, T = 0.0, T0
    for _ in range(N):
        r = B85.rate(x, T); dT = (-B85.dH(T) * r + Ua * (Tc - T)) / B85.ncp(x, T); x, T = x + h * r, T + h * dT
    return x / B85.a


T0j, Tcj, Uaj, Vj = REF['jacket']
s = b.sheet('Cooled PFR', 'Jacketed PFR for X = 0.95', 'dξ/dV = r, dT/dV = (−ΔHr r + Ua (Tc − T))/Σ ni cp,i; Solver: minimize V changing T0, Tc, Ua, V with X = 0.95 and T ≤ 890 K.')
pos = s.rows([('T0', round(T0j, 6), 'K', 'Solver variable', 'Tj0', 'goal'), ('Tc', round(Tcj, 6), 'K', 'Solver variable', 'Tcj', 'goal'),
              ('Ua', round(Uaj, 4), 'W/(m3 K)', 'Solver variable', 'Uaj', 'goal'), ('V', round(Vj, 6), 'm3', 'Solver variable and objective', 'Vj', 'goal'),
              ('N', 400, '-', 'Euler steps', 'Nj', 'in'), ('X out', 0, '-', 'constraint = 0.95', 'Xj', 'res'), ('T max', 0, 'K', 'constraint ≤ 890', 'Tmj', 'res', '0.0')], fmt='0.0000')
s.header(['V (m3)', 'ξ (mol/s)', 'T (K)', 'K′', 'r', 'ΔHr', 'Σ ni cp,i']); r0 = s.r
for i in range(401):
    r = r0 + i; p = r - 1; x, T = 'B%d' % r, 'C%d' % r
    row = [0, 0, '=Tj0'] if i == 0 else ['=A%d+Vj/Nj' % p, '=B%d+Vj/Nj*E%d' % (p, p), '=C{p}+Vj/Nj*(-F{p}*E{p}+Uaj*(Tcj-C{p}))/G{p}'.format(p=p)]
    row += ['=' + Kp(x, T), '=' + rate(x, T, 'D%d' % r), '=' + th.dH(nu, T), '=' + ncp(x, T)]
    for j, v in enumerate(row):
        c = s.ws.cell(r, 1 + j, v); c.number_format = '0.0000' if j < 3 else '0.000E+00'; c.border = BOX
r1 = r0 + 400
s.ws.cell(pos['Xj'], 2).value = '=B%d/a_' % r1; s.ws.cell(pos['Tmj'], 2).value = '=MAX(C%d:C%d)' % (r0, r1)
b.solver_model(s.ws, s.ref(pos['Vj']), "'Cooled PFR'!$B$%d:$B$%d" % (pos['Tj0'], pos['Vj']), cons=[(s.ref(pos['Xj']), 2, 0.95), (s.ref(pos['Tmj']), 1, 890)])
s.chart(2, [3], r0, r1, 'J4', 'Path in the extent-temperature plane', 'ξ (mol/s)', 'T (K)', w=12, h=7)
b.check('Xj', jac_ref(T0j, Tcj, Uaj, Vj), 1e-5)
b.save()
print('case 8.5 done')
