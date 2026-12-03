"""Excel workbook of case study 8.4 (ethylbenzene dehydrogenation)."""
import os, sys
from xl_thermo import *
import numpy as np
sys.path.insert(0, os.path.join(ROOT, 'ch08', 'examples'))
import warnings; warnings.filterwarnings('ignore')
import case_8_4 as C4
from _thermo84 import DATA, SP

CH = 'ch08'
b = Book(CH, 'case_8_4', 'Case study 8.4 - Dehydrogenation of ethylbenzene: adiabatic and heated PFR and CSTR',
         'EB = ST + H2 (1, reversible), EB -> BZ + C2H4 (2); 1000 mol/h EB + 9000 mol/h steam at 900 K and 1 bar, V = 250 L',
         [('Thermo', 'Appendix A1 data: cp(T), H(T), K1(T) are computed in every row from these cells'),
          ('Data', 'kinetics (Sheel and Crowe, pseudo-homogeneous on the bed volume), feed, heating medium'),
          ('PFR adiabatic, PFR heated', 'explicit Euler in V with N = 100 steps (as in the text: N = 5, 10, 25, 100 give the convergence)'),
          ('CSTR', 'unknowns x1 = ξ1, x2 = ξ2 (mol/s) and T (yellow): Solver with the two mass balances and the enthalpy balance as constraints')])
th = Thermo(b, DATA, SP)
s = b.sheet('Data', 'Case 8.4 - data', '')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('p0', 1e5, 'Pa', 'standard state', 'p0', 'in'), ('P', 1e5, 'Pa', '', 'P_', 'in'),
        ('k10', 1.47e5, '1/s', '', 'k10', 'in'), ('E1', 90.98e3, 'J/mol', '', 'E1_', 'in'), ('k20', 9.02e10, '1/s', '', 'k20', 'in'), ('E2', 207.99e3, 'J/mol', '', 'E2_', 'in'),
        ('n EB fed', '=1000/3600', 'mol/s', '', 'nEB0', 'calc'), ('n steam fed', '=9000/3600', 'mol/s', '', 'nW', 'calc'),
        ('T0', 900, 'K', 'inlet', 'T0', 'in'), ('V', 0.25, 'm3', '', 'Vr', 'in'), ('Ta', 925, 'K', 'heating medium', 'Ta', 'in'), ('UA', 1000, 'W/K', '', 'UA', 'in'),
        ('U av = UA/V', '=UA/Vr', 'W/(m3 K)', '', 'uav', 'calc'), ('N (Euler steps)', 100, '-', 'the tables have 100 rows', 'Nst', 'in')], fmt='0.0000')

n = {'EB': lambda x1, x2: '(nEB0-%s-%s)' % (x1, x2), 'ST': lambda x1, x2: x1, 'H2': lambda x1, x2: x1, 'BZ': lambda x1, x2: x2, 'C2H4': lambda x1, x2: x2,
     'H2O': lambda x1, x2: 'nW'}
ntot = lambda x1, x2: '(nEB0+nW+%s+%s)' % (x1, x2)
NU1 = [-1, 1, 1, 0, 0, 0]; NU2 = [-1, 0, 0, 1, 1, 0]


def KC(T): return '(%s*p0/(R_gas*%s))' % (th.K(NU1, T, 'R_gas'), T)
def ncp(x1, x2, T): return '(' + '+'.join('%s*%s' % (n[sp](x1, x2), th.cp(sp, T)) for sp in SP) + ')'
def Hflow(x1, x2, T): return '(' + '+'.join('%s*%s' % (n[sp](x1, x2), th.H(sp, T)) for sp in SP) + ')'


for lab, heated in (('adiabatic', 0), ('heated', 1)):
    tg = lab[:2]
    s = b.sheet('PFR %s' % lab, 'Case 8.4 - PFR, %s' % lab, 'dx1/dV = r1, dx2/dV = r2, dT/dV = (−ΔH1 r1 − ΔH2 r2 + q)/Σ ni cp,i, q = U av (Ta − T) (heated only).')
    pos = s.rows([('heating (1 = yes)', heated, '-', '', 'ht_' + tg, 'in'), ('h = V/N', '=Vr/Nst', 'm3', '', 'h_' + tg, 'calc', '0.0000'),
                  ('X1 out', 0, '-', 'to styrene', 'X1_' + tg, 'res'), ('X2 out', 0, '-', 'to benzene', 'X2_' + tg, 'res'), ('X out', 0, '-', '', 'X_' + tg, 'res'),
                  ('Φ ST', 0, '-', '', 'Phi_' + tg, 'res'), ('T out', 0, 'K', '', 'To_' + tg, 'res', '0.0')], fmt='0.0000')
    heads = ['V (m3)', 'x1 (mol/s)', 'x2 (mol/s)', 'T (K)', 'k1', 'k2', 'KC', 'C EB', 'C ST', 'C H2', 'r1', 'r2', 'ΔH1', 'ΔH2', 'Σ ni cp,i', 'q']
    s.header(heads); r0 = s.r; N = 100
    for i in range(N + 1):
        r = r0 + i; p = r - 1
        if i == 0:
            row = [0, 0, 0, '=T0']
        else:
            row = ['=A%d+h_%s' % (p, tg), '=B%d+h_%s*K%d' % (p, tg, p), '=C%d+h_%s*L%d' % (p, tg, p),
                   '=D{p}+h_{t}*(-M{p}*K{p}-N{p}*L{p}+P{p})/O{p}'.format(p=p, t=tg)]
        T, x1, x2 = 'D%d' % r, 'B%d' % r, 'C%d' % r
        conc = lambda sp: '%s/%s*P_/(R_gas*%s)' % (n[sp](x1, x2), ntot(x1, x2), T)
        row += ['=k10*EXP(-E1_/(R_gas*%s))' % T, '=k20*EXP(-E2_/(R_gas*%s))' % T, '=' + KC(T), '=' + conc('EB'), '=' + conc('ST'), '=' + conc('H2'),
                '=E{0}*(H{0}-I{0}*J{0}/G{0})'.format(r), '=F{0}*H{0}'.format(r), '=' + th.dH(NU1, T), '=' + th.dH(NU2, T), '=' + ncp(x1, x2, T),
                '=ht_%s*uav*(Ta-%s)' % (tg, T)]
        for j, v in enumerate(row):
            c = s.ws.cell(r, 1 + j, v); c.number_format = '0.00000' if j < 4 else '0.000E+00'; c.border = BOX; c.font = fN
    r1 = r0 + N
    s.ws.cell(pos['X1_' + tg], 2).value = '=B%d/nEB0' % r1; s.ws.cell(pos['X2_' + tg], 2).value = '=C%d/nEB0' % r1
    s.ws.cell(pos['X_' + tg], 2).value = '=X1_{0}+X2_{0}'.format(tg).replace('X1_', 'X1_').replace('X2_', 'X2_')
    s.ws.cell(pos['Phi_' + tg], 2).value = '=X1_{0}/(X1_{0}+X2_{0})'.format(tg); s.ws.cell(pos['To_' + tg], 2).value = '=D%d' % r1
    s.chart(1, [4], r0, r1, 'R4', 'Temperature', 'V (m3)', 'T (K)', w=12, h=7)
    e1, e2, Te = C4.pfr_euler(bool(heated), 100)
    b.check('X1_' + tg, e1, 1e-5); b.check('X2_' + tg, e2, 1e-5); b.check('To_' + tg, Te, 1e-6)

s = b.sheet('CSTR', 'Case 8.4 - CSTR of 250 L', 'Residuals: (x1 − r1 V)/nEB0, (x2 − r2 V)/nEB0, [Σ ni Hi(T) − Σ ni0 Hi(T0) − Q]/1e4, Q = UA (Ta − T) (heated only).')
s.rows([('Σ ni0 Hi(T0)', '=' + Hflow('0', '0', 'T0'), 'W', 'inlet enthalpy flow', 'H0', 'calc', '0.0')])
for lab, heated in (('adiabatic', 0), ('heated', 1)):
    tg = 'c' + lab[:2]; sol = C4.cstr_all(bool(heated))[0]
    s.section('CSTR %s' % lab)
    x1, x2, T = 'x1_' + tg, 'x2_' + tg, 'T_' + tg
    conc = lambda sp: '%s/%s*P_/(R_gas*%s)' % (n[sp](x1, x2), ntot(x1, x2), T)
    r1e = '(k10*EXP(-E1_/(R_gas*{T}))*({a}-{b}*{c}/{K}))'.format(T=T, a=conc('EB'), b=conc('ST'), c=conc('H2'), K=KC(T))
    r2e = '(k20*EXP(-E2_/(R_gas*{T}))*{a})'.format(T=T, a=conc('EB'))
    s.rows([('heating', heated, '-', '', 'ht_' + tg, 'in'), ('x1', round(sol[0], 12), 'mol/s', 'Solver variable', x1, 'goal'),
            ('x2', round(sol[1], 12), 'mol/s', 'Solver variable', x2, 'goal'), ('T', round(sol[2], 8), 'K', 'Solver variable', T, 'goal'),
            ('residual 1', '=(%s-%s*Vr)/nEB0' % (x1, r1e), '-', '= 0', 'g1_' + tg, 'calc', '0.0E+00'),
            ('residual 2', '=(%s-%s*Vr)/nEB0' % (x2, r2e), '-', '= 0', 'g2_' + tg, 'calc', '0.0E+00'),
            ('residual energy', '=(%s-H0-ht_%s*UA*(Ta-%s))/1E4' % (Hflow(x1, x2, T), tg, T), '-', '= 0', 'g3_' + tg, 'calc', '0.0E+00'),
            ('X', '=(%s+%s)/nEB0' % (x1, x2), '-', '', 'XC_' + tg, 'res'), ('Φ ST', '=%s/(%s+%s)' % (x1, x1, x2), '-', '', 'PhiC_' + tg, 'res')], fmt='0.00000')
    for g in ('g1_', 'g2_', 'g3_'): b.check(g + tg, 0)
    b.check('XC_' + tg, (sol[0] + sol[1]) / C4.nEB0)
b.save()
print('case 8.4 done')
