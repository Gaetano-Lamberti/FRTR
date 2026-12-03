"""Excel workbooks of case studies 8.6 (methanation) and 8.7 (series-parallel reactions in a tube)."""
import os, sys
from xl_thermo import *
import numpy as np
sys.path.insert(0, os.path.join(ROOT, 'ch08', 'examples'))
import warnings; warnings.filterwarnings('ignore')
import _m5T as M
from _thermo86 import DATA as D86, SP as SP86
from _eq86 import equil

CH = 'ch08'
# ======================================================================== Case 8.6
b = Book(CH, 'case_8_6', 'Case study 8.6 - Methanation of a treated flue gas (Sabatier)',
         'CO2 + 4 H2 = CH4 + 2 H2O (1), CO + 3 H2 = CH4 + H2O (2), CO2 + H2 = CO + H2O (3); isothermal PFR at 598 K and 5 bar, LHHW kinetics (model M5)',
         [('Thermo', 'Appendix A1 data: the equilibrium constants K1, K2, K3 at T'),
          ('Data', 'feed (kmol/h → mol/s), kinetic and adsorption constants at T'),
          ('Equilibrium', 'equilibrium composition: unknowns ξ1, ξ3 (yellow), Solver with the two equilibrium conditions'),
          ('PFR (Euler)', 'explicit Euler in W up to 284 kg (XA = 0.5), as in the text: 1000 steps'),
          ('PFR (RK4, log W)', 'the whole bed, W from 0.01 kg to 1000 t: RK4 in ln W (dF/d ln W = W dF/dW), 800 steps; stages in the columns on the right')])
th = Thermo(b, D86, SP86)
s = b.sheet('Data', 'Case 8.6 - data', 'Rates in mol/(kg s) with pressures in bar; D² = (1 + √(K_H2 p_H2) + K_CO p_CO + K_H2O p_H2O/p_H2 + K_CH4 p_CH4)².')
rows = [('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('T', 598, 'K', '', 'T_', 'in'), ('T0 (reference of the constants)', 598, 'K', '', 'Tk0', 'in'), ('P', 5.0, 'bar', '', 'P_', 'in')]
for i, (sp, f) in enumerate(zip(SP86, [11.2, 45.92, 0, 0, 0, 88.8])):
    rows.append(('feed %s' % sp, f, 'kmol/h', '', 'Ff_%s' % sp, 'in'))
for j, (kk, E) in enumerate(zip(M.kT0, M.EA)):
    rows += [('k%d at T0' % (j + 1), kk, 'mol/(kg s bar^n)', '', 'kz%d' % (j + 1), 'in'), ('E%d' % (j + 1), E, 'J/mol', '', 'Ez%d' % (j + 1), 'in'),
             ('k%d at T' % (j + 1), '=kz{0}*EXP(-Ez{0}/R_gas*(1/T_-1/Tk0))'.format(j + 1), '', '', 'kr%d' % (j + 1), 'calc', '0.00000')]
for sp in ('H2', 'CO', 'H2O', 'CH4'):
    rows += [('K %s at T0' % sp, M.KT0[sp], '1/bar', '', 'Kz_' + sp, 'in'), ('ΔH ads %s' % sp, M.DHA[sp], 'J/mol', '', 'Ha_' + sp, 'in'),
             ('K %s at T' % sp, '=Kz_{0}*EXP(-Ha_{0}/R_gas*(1/T_-1/Tk0))'.format(sp), '', '', 'Ka_' + sp, 'calc', '0.00000')]
NU86 = [[-1, -4, 0, 1, 2, 0], [0, -3, -1, 1, 1, 0], [-1, -1, 1, 0, 1, 0]]
for j in range(3):
    rows.append(('K%d at T' % (j + 1), '=' + th.K(NU86[j], 'T_', 'R_gas'), '-', 'equilibrium constant (pressures in bar)', 'Keq%d' % (j + 1), 'res', '0.000E+00'))
s.rows(rows, fmt='0.0000')
pr = M.par(598.0)
for j in range(3): b.check('Keq%d' % (j + 1), pr[2][j], 1e-4)


def rates86(F):
    """F: list of 6 cell texts (mol/s); returns the 3 rate expressions and the D² expression"""
    tot = '(' + '+'.join(F) + ')'
    p = ['MAX(P_*%s/%s,1E-30)' % (f, tot) for f in F]
    pCO2, pH2, pCO, pCH4, pH2O = p[:5]
    D2 = '(1+SQRT(Ka_H2*{h})+Ka_CO*{co}+Ka_H2O*{w}/{h}+Ka_CH4*{m})^2'.format(h=pH2, co=pCO, w=pH2O, m=pCH4)
    r1 = 'kr1*{c}*SQRT({h})*(1-{m}*{w}^2/({c}*{h}^4)/Keq1)/{D}'.format(c=pCO2, h=pH2, m=pCH4, w=pH2O, D=D2)
    r2 = 'kr2*{co}*SQRT({h})*(1-{m}*{w}/({co}*{h}^3)/Keq2)/{D}'.format(co=pCO, h=pH2, m=pCH4, w=pH2O, D=D2)
    r3 = 'kr3*{c}*(1-{co}*{w}/({c}*{h})/Keq3)/{D}'.format(c=pCO2, co=pCO, h=pH2, w=pH2O, D=D2)
    return [r1, r2, r3], D2


# ---- equilibrium
Fe, Xe = equil(598.0)
F0d = np.array([11.2, 45.92, 0, 0, 0, 88.8]); x1e = Fe[3] - 0; x3e = Fe[2]
s = b.sheet('Equilibrium', 'Equilibrium at T and P', 'F = F0 + ν1 ξ1 + ν3 ξ3 (kmol/h); conditions K1 = pCH4 pH2O²/(pCO2 pH2⁴), K3 = pCO pH2O/(pCO2 pH2), as logarithms.')
pos = s.rows([('ξ1', round(x1e, 10), 'kmol/h', 'Solver variable', 'xe1', 'goal'), ('ξ3', round(x3e, 12), 'kmol/h', 'Solver variable', 'xe3', 'goal')], fmt='0.000000')
Fx = ['(Ff_%s+%g*xe1+%g*xe3)' % (sp, NU86[0][i], NU86[2][i]) for i, sp in enumerate(SP86)]
tot = '(' + '+'.join(Fx) + ')'
p = ['(P_*%s/%s)' % (f, tot) for f in Fx]
s.rows([('residual K1', '=LN(%s*%s^2)-LN(Keq1*%s*%s^4)' % (p[3], p[4], p[0], p[1]), '-', '= 0', 'eq1', 'calc', '0.0E+00'),
        ('residual K3', '=LN(%s*%s)-LN(Keq3*%s*%s)' % (p[2], p[4], p[0], p[1]), '-', '= 0', 'eq3', 'calc', '0.0E+00'),
        ('X CO2 at equilibrium', '=1-%s/Ff_CO2' % Fx[0], '-', '', 'Xeq', 'res'), ('CH4 yield', '=%s/Ff_CO2' % Fx[3], '-', '', None, 'res')], head=False, fmt='0.00000')
b.solver_model(s.ws, s.ref(pos['xe1']), "'Equilibrium'!$B$%d:$B$%d" % (pos['xe1'], pos['xe3']),
               cons=[("'Equilibrium'!$B$%d" % (pos['xe3'] + 1), 2, 0), ("'Equilibrium'!$B$%d" % (pos['xe3'] + 2), 2, 0)])
b.check('eq1', 0, 1e-5); b.check('eq3', 0, 1e-5); b.check('Xeq', Xe, 1e-5)

# ---- Euler up to 284 kg
s = b.sheet('PFR (Euler)', 'PFR, explicit Euler in W up to 284 kg', 'dF/dW = νᵀ r, F in mol/s, W in kg.')
pos = s.rows([('W end', 284.17, 'kg', '', 'Wend', 'in'), ('N', 1000, '-', 'the table has 1000 steps', 'NW', 'in'), ('h', '=Wend/NW', 'kg', '', 'hW', 'calc'),
              ('X CO2 at W end', 0, '-', '', 'XWe', 'res')], fmt='0.00000')
heads = ['W (kg)'] + ['F %s' % sp for sp in SP86] + ['r1', 'r2', 'r3', 'D²', 'X CO2']
s.header(heads); r0 = s.r; N = 1000
FL = [get_column_letter(2 + j) for j in range(6)]
for i in range(N + 1):
    r = r0 + i; q = r - 1
    if i == 0:
        row = [0] + ['=Ff_%s/3.6+%s' % (sp, '1E-12' if sp in ('CO', 'CH4', 'H2O') else '0') for sp in SP86]
    else:
        row = ['=A%d+hW' % q] + ['=%s%d+hW*(%s)' % (FL[j], q, '+'.join('%g*%s%d' % (NU86[k][j], 'HIJ'[k], q) for k in range(3) if NU86[k][j])) if any(NU86[k][j] for k in range(3))
                                 else '=%s%d' % (FL[j], q) for j in range(6)]
    rr, D2 = rates86(['%s%d' % (L, r) for L in FL])
    row += ['=' + x for x in rr] + ['=' + D2, '=1-B%d/(Ff_CO2/3.6)' % r]
    for j, v in enumerate(row):
        c = s.ws.cell(r, 1 + j, v); c.number_format = '0.000000'; c.border = BOX
s.ws.cell(pos['XWe'], 2).value = '=L%d' % (r0 + N)


def eulerW(Wend, N):
    h = Wend / N; F = M.F0 + np.array([0, 0, 1e-12, 1e-12, 1e-12, 0])
    for _ in range(N): F = F + h * (M.NU.T @ M.rates(F, 598.0, False, pr)[0])
    return 1 - F[0] / M.F0[0]


b.check('XWe', eulerW(284.17, 1000), 1e-6)

# ---- RK4 on ln W, stage cells
s = b.sheet('PFR (RK4, log W)', 'PFR from 0.01 kg to 1000 t: RK4 in u = ln W', 'dF/du = W νᵀ r. Results: W for given conversions by interpolation in the table.')
pos = s.rows([('W start', 0.01, 'kg', '', 'Wst', 'in'), ('W end', 1e6, 'kg', '', 'Wen', 'in'), ('steps', 800, '-', 'the table has 800 steps', 'NL', 'in'),
              ('Δu', '=(LN(Wen)-LN(Wst))/NL', '-', '', 'du', 'calc'), ('W for X = 0.5', 0, 'kg', '', 'Wx50', 'res', '0.0'), ('W for X = 0.9', 0, 'kg', '', 'Wx90', 'res', '0'),
              ('X at the end', 0, '-', '', 'Xend', 'res')], fmt='0.00000')
# columns: u, W, X, F(6) | stage1: r(3), d(6) | stage2: Fs(6), r(3), d(6) | stage3 ... | stage4 ...
col = 1
heads = ['u = ln W', 'W (kg)', 'X CO2'] + ['F %s' % sp for sp in SP86]
stage_cols = []
c0 = 10
for q in range(4):
    cs = {}
    if q > 0:
        cs['F'] = [get_column_letter(c0 + j) for j in range(6)]; heads += ['s%d F %s' % (q + 1, sp) for sp in SP86]; c0 += 6
    else:
        cs['F'] = [get_column_letter(4 + j) for j in range(6)]
    cs['r'] = [get_column_letter(c0 + j) for j in range(3)]; heads += ['s%d r%d' % (q + 1, j + 1) for j in range(3)]; c0 += 3
    cs['d'] = [get_column_letter(c0 + j) for j in range(6)]; heads += ['s%d dF %s' % (q + 1, sp) for sp in SP86]; c0 += 6
    stage_cols.append(cs)
s.header(heads); r0 = s.r; N = 800
FL = [get_column_letter(4 + j) for j in range(6)]
for i in range(N + 1):
    r = r0 + i; q_ = r - 1; cells = {}
    if i == 0:
        cells['A'] = '=LN(Wst)'
        for j, sp in enumerate(SP86): cells[FL[j]] = '=Ff_%s/3.6+%s' % (sp, '1E-12' if sp in ('CO', 'CH4', 'H2O') else '0')
    else:
        cells['A'] = '=A%d+du' % q_
        for j in range(6):
            d = [stage_cols[k]['d'][j] for k in range(4)]
            cells[FL[j]] = '=%s%d+du/6*(%s%d+2*%s%d+2*%s%d+%s%d)' % (FL[j], q_, d[0], q_, d[1], q_, d[2], q_, d[3], q_)
    cells['B'] = '=EXP(A%d)' % r; cells['C'] = '=1-D%d/(Ff_CO2/3.6)' % r
    for q in range(4):
        cs = stage_cols[q]
        if q > 0:
            fac = '/2' if q < 3 else ''
            for j in range(6):
                cells[cs['F'][j]] = '=%s%d+du%s*%s%d' % (FL[j], r, fac, stage_cols[q - 1]['d'][j], r)
        rr, D2 = rates86(['%s%d' % (L, r) for L in cs['F']])
        for j in range(3): cells[cs['r'][j]] = '=' + rr[j]
        Wq = ['B%d' % r, 'EXP(A%d+du/2)' % r, 'EXP(A%d+du/2)' % r, 'EXP(A%d+du)' % r][q]
        for j in range(6):
            terms = '+'.join('%g*%s%d' % (NU86[k][j], cs['r'][k], r) for k in range(3) if NU86[k][j])
            cells[cs['d'][j]] = ('=%s*(%s)' % (Wq, terms)) if terms else 0
    for L, v in cells.items():
        c = s.ws['%s%d' % (L, r)]; c.value = v; c.number_format = '0.000000'
r1 = r0 + N
s.ws.cell(pos['Wx50'], 2).value = '=EXP(FORECAST(0.5,OFFSET(A{0},MATCH(0.5,C{0}:C{1},1)-1,0,2,1),OFFSET(C{0},MATCH(0.5,C{0}:C{1},1)-1,0,2,1)))'.format(r0, r1)
s.ws.cell(pos['Wx90'], 2).value = '=EXP(FORECAST(0.9,OFFSET(A{0},MATCH(0.9,C{0}:C{1},1)-1,0,2,1),OFFSET(C{0},MATCH(0.9,C{0}:C{1},1)-1,0,2,1)))'.format(r0, r1)
s.ws.cell(pos['Xend'], 2).value = '=C%d' % r1
s.chart(2, [3], r0, r1, 'K4', 'Figure 8.12 (b): conversion of CO2', 'W (kg)', 'X CO2', log='x', w=14, h=7)
sol = M.pfr(598.0)
b.check('Wx90', M.W_for(sol, 0.9), 3e-3); b.check('Wx50', M.W_for(sol, 0.5), 3e-3)
b.save()
print('case 8.6 done')

# ======================================================================== Case 8.7
import _base87 as B7
b = Book(CH, 'case_8_7', 'Case study 8.7 - Series-parallel reactions in a tubular reactor',
         'A + B -> C (r1 = k1 CA CB), 2 C -> B + D (r2 = k2 CC²) at 40 bar with inert, tube D = 0.10 m; isothermal, cooled and adiabatic',
         [('Kinetics', 'Arrhenius parameters from the rate constants at 300 and 330 K (Table 8.10; the fit of the batch data is in ch04/excel/ex_4_20.xlsx)'),
          ('Isothermal, Cooled, Adiabatic', 'RK4 in z (Δz = 0.005 m) for F_A, F_B, F_C, F_D and T; stage slopes in the columns on the right'),
          ('Euler', 'the cooled tube with explicit Euler and Δz = 0.5 m, as in the text')])
s = b.sheet('Kinetics', 'Case 8.7 - kinetics and data', 'k in L/(mol min) from the fit; in the tube k is in m3/(mol s): × 1e-3/60.')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('k1 at 300 K', B7.fit['300']['k'][0], 'L/(mol min)', '', 'k1a', 'in'), ('k1 at 330 K', B7.fit['330']['k'][0], 'L/(mol min)', '', 'k1b', 'in'),
        ('k2 at 300 K', B7.fit['300']['k'][1], 'L/(mol min)', '', 'k2a', 'in'), ('k2 at 330 K', B7.fit['330']['k'][1], 'L/(mol min)', '', 'k2b', 'in'),
        ('E1', '=R_gas*LN(k1b/k1a)/(1/300-1/330)', 'J/mol', '', 'E1_', 'res', '0'), ('k01', '=k1a*EXP(E1_/(R_gas*300))', 'L/(mol min)', '', 'k01', 'res', '0.000E+00'),
        ('E2', '=R_gas*LN(k2b/k2a)/(1/300-1/330)', 'J/mol', '', 'E2_', 'res', '0'), ('k02', '=k2a*EXP(E2_/(R_gas*300))', 'L/(mol min)', '', 'k02', 'res', '0.000E+00'),
        ('P', 40e5, 'Pa', '', 'P_', 'in'), ('F total fed', 0.1, 'mol/s', '25% A, 25% B, 50% inert', 'Ft0', 'in'),
        ('cp A', 40, 'J/(mol K)', '', 'cpA', 'in'), ('cp B', 30, 'J/(mol K)', '', 'cpB', 'in'), ('cp C', 70, 'J/(mol K)', '', 'cpC', 'in'), ('cp D', 110, 'J/(mol K)', '', 'cpD', 'in'),
        ('cp I', 29, 'J/(mol K)', '', 'cpI', 'in'), ('ΔH1', -10e3, 'J/mol', '', 'dH1', 'in'), ('ΔH2', -5e3, 'J/mol', '', 'dH2', 'in'),
        ('D', 0.100, 'm', '', 'Dt', 'in'), ('Ac', '=PI()*Dt^2/4', 'm2', '', 'Ac', 'calc', '0.000000'), ('U', 8.0, 'W/(m2 K)', '', 'U_', 'in'),
        ('T jacket', 300, 'K', '', 'Tj', 'in'), ('T0', 300, 'K', '', 'T0', 'in')], fmt='0.0000')
b.check('E1_', B7.E1, 1e-6); b.check('E2_', B7.E2, 1e-6)


def rhs87(mode):
    def f(t, y):
        FA, FB, FC, FD, T = y
        tot = '(%s+%s+%s+%s+Ft0*0.5)' % (FA, FB, FC, FD)
        C = lambda Fi: '(%s/%s*P_/(R_gas*%s))' % (Fi, tot, T)
        k1 = '(k01*EXP(-E1_/(R_gas*%s))*1E-3/60)' % T; k2 = '(k02*EXP(-E2_/(R_gas*%s))*1E-3/60)' % T
        r1 = '(%s*%s*%s)' % (k1, C(FA), C(FB)); r2 = '(%s*%s^2)' % (k2, C(FC))
        ncp = '(%s*cpA+%s*cpB+%s*cpC+%s*cpD+Ft0*0.5*cpI)' % (FA, FB, FC, FD)
        q = '(U_*PI()*Dt*(Tj-%s))' % T if mode == 'cool' else '0'
        dT = '0' if mode == 'iso' else '((Ac*(-dH1*%s-dH2*%s)+%s)/%s)' % (r1, r2, q, ncp)
        return ['(-Ac*%s)' % r1, '(Ac*(-%s+%s))' % (r1, r2), '(Ac*(%s-2*%s))' % (r1, r2), '(Ac*%s)' % r2, dT]
    return f


for mode, lab in (('iso', 'Isothermal'), ('cool', 'Cooled'), ('ad', 'Adiabatic')):
    s = b.sheet(lab, 'Case 8.7 - %s tube' % lab.lower(), 'dFi/dz = Ac Σ νij rj; dT/dz = [Ac Σ(−ΔHj) rj + U π D (Tj − T)]/Σ Fi cp,i.')
    tg = mode
    pos = s.rows([('Δz', 0.005, 'm', '', 'dz_' + tg, 'in'), ('CC max', 0, 'mol/L', '', 'Cm_' + tg, 'res'), ('z of the maximum', 0, 'm', '', 'zm_' + tg, 'res', '0.000'),
                  ('T max', 0, 'K', '', 'Tm_' + tg, 'res', '0.0')], fmt='0.00000')
    r0, r1, L = rk4cols(s, ['z (m)', 'F A', 'F B', 'F C', 'F D', 'T (K)', 'CC (mol/L)'], ['=Ft0*0.25', '=Ft0*0.25', 0, 0, '=T0'], rhs87(mode), 'dz_' + tg, 1000,
                        extra=[lambda r, t, y: '=%s/(%s+%s+%s+%s+Ft0*0.5)*P_/(R_gas*%s)/1000' % (y[2], y[0], y[1], y[2], y[3], y[4])])
    s.ws.cell(pos['Cm_' + tg], 2).value = '=MAX(G%d:G%d)' % (r0, r1)
    s.ws.cell(pos['zm_' + tg], 2).value = '=INDEX(A%d:A%d,MATCH(Cm_%s,G%d:G%d,0))' % (r0, r1, tg, r0, r1)
    s.ws.cell(pos['Tm_' + tg], 2).value = '=MAX(F%d:F%d)' % (r0, r1)
    s.chart(1, [7], r0, r1, 'AE4', 'Concentration of C', 'z (m)', 'CC (mol/L)', w=12, h=7)
    s.chart(1, [6], r0, r1, 'AE20', 'Temperature', 'z (m)', 'T (K)', w=12, h=7)
    z, y = B7.pfr(mode, 5, 50001); F = y[:5]; T = y[5]; Cc = F[2] / F.sum(0) * B7.P / (8.314 * T) / 1000; j = np.argmax(Cc)
    b.check('Cm_' + tg, Cc[j], 1e-4); b.check('zm_' + tg, z[j], 1e-2); b.check('Tm_' + tg, T.max(), 1e-4)
s = b.sheet('Euler', 'Case 8.7 - cooled tube, explicit Euler', 'The text compares Δz = 0.5, 0.25, 0.1, 0.05 m: change Δz (the table has 10 steps).')
pos = s.rows([('Δz', 0.5, 'm', '', 'dz_eu', 'in'), ('CC max', 0, 'mol/L', '', 'Cm_eu', 'res')], fmt='0.00000')
r0, r1, L = euler(s, ['z (m)', 'F A', 'F B', 'F C', 'F D', 'T (K)', 'CC (mol/L)'], ['=Ft0*0.25', '=Ft0*0.25', 0, 0, '=T0'], rhs87('cool'), 'dz_eu', 10,
                  extra=[lambda r, t, y: '=%s/(%s+%s+%s+%s+Ft0*0.5)*P_/(R_gas*%s)/1000' % (y[2], y[0], y[1], y[2], y[3], y[4])], fmt='0.00000')
s.ws.cell(pos['Cm_eu'], 2).value = '=MAX(G%d:G%d)' % (r0, r1)
e = B7.euler('cool', 0.5, 5); Fe = e[:, 1:6].T; Te = e[:, 6]; Ce = Fe / Fe.sum(0) * B7.P / (8.314 * Te) / 1000
b.check('Cm_eu', Ce[2].max(), 1e-6)
b.save()
print('case 8.7 done')
