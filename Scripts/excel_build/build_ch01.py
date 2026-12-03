"""Excel workbooks of Chapter 1 (examples 1.1-1.3, problems 1.1-1.7)."""
from xl_common import *

CH = 'ch01'
SPEC = '0.0000'


def composition(fname, title, sub, species, M, x, p, T, checks, pname='p', punit='Pa'):
    """mole fractions -> molar mass, mass fractions, concentrations, densities (ideal gas)"""
    b = Book(CH, fname, title, sub, [('Solution', 'ideal gas: C = p/(RT), Ci = xi C, rho_i = Ci Mi')])
    s = b.sheet('Solution', title, 'Change the composition, p or T (blue cells).')
    s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), (pname, p, punit, '', 'p_', 'in'), ('T', T, 'K', '', 'T_', 'in'),
            ('C = p/(RT)', '=p_/(R_gas*T_)', 'mol/m3', 'total concentration', 'C_tot', 'res')], fmt='0.000')
    s.r += 1
    r0, r1 = s.table(['species', 'xi', 'Mi (g/mol)', 'xi Mi', 'ωi', 'Ci (mol/m3)', 'ρi (kg/m3)'], len(species), [
        lambda i, r: species[i], lambda i, r: x[i], lambda i, r: M[i], lambda i, r: '=B%d*C%d' % (r, r),
        lambda i, r: '=D%d/M_mix' % r, lambda i, r: '=B%d*C_tot' % r, lambda i, r: '=F%d*C%d/1000' % (r, r)],
        fmt=['General', '0.0000', '0.0000', '0.0000', '0.0000', '0.00', '0.0000'])
    for r in range(r0, r1 + 1):
        s.ws.cell(r, 2).font = fBlue; s.ws.cell(r, 3).font = fBlue
    s.rows([('sum of xi', '=SUM(B%d:B%d)' % (r0, r1), '-', 'must be 1', None, 'calc'),
            ('M (mixture)', '=SUM(D%d:D%d)' % (r0, r1), 'g/mol', 'Σ xi Mi', 'M_mix', 'res'),
            ('ρ = C M', '=C_tot*M_mix/1000', 'kg/m3', '', 'rho_', 'res'),
            ('Σ ρi', '=SUM(G%d:G%d)' % (r0, r1), 'kg/m3', 'check: equals ρ', None, 'calc')], fmt='0.0000')
    for k, v in checks.items():
        b.check(k, v)
    for i, w in enumerate(checks.get('_w', [])):
        pass
    return b, s, r0


# ---------------- Example 1.1
b, s, r0 = composition('ex_1_1', 'Example 1.1 - Converting between composition measures', 'CH4 + 3 H2O at 800 K and 20 bar',
                       ['CH4', 'H2O'], [16.043, 18.015], [0.25, 0.75], 20e5, 800, dict(M_mix=17.5225, C_tot=300.698, rho_=5.26895))
b.check("'Solution'!E%d" % r0, 0.228894); b.check("'Solution'!F%d" % (r0 + 1), 225.523)
b.save()

# ---------------- Problem 1.1
b, s, r0 = composition('pr_1_1', 'Problem 1.1 - Composition of air', 'Air as 79% N2 and 21% O2 at 25 °C and 1 atm',
                       ['N2', 'O2'], [28.0134, 31.9988], [0.79, 0.21], 101325, 298.15, dict(M_mix=28.8505, C_tot=40.8752, rho_=1.17929))
b.check("'Solution'!E%d" % r0, 0.767092)
b.save()

# ---------------- Problem 1.2
b = Book(CH, 'pr_1_2', 'Problem 1.2 - Aqueous solution of acetic acid', '10 wt% acetic acid in water, density 1013 kg/m3')
s = b.sheet('Solution', 'Problem 1.2 - 10 wt% acetic acid', 'Basis: 100 g of solution.')
s.rows([('mass fraction of acid', 0.10, '-', '', 'w_a', 'in'), ('M acid', 60.052, 'g/mol', 'CH3COOH', 'M_a', 'in'),
        ('M water', 18.0153, 'g/mol', '', 'M_w', 'in'), ('density', 1013, 'kg/m3', '', 'rho', 'in'),
        ('moles of acid in 100 g', '=100*w_a/M_a', 'mol', '', 'n_a', 'calc'), ('moles of water in 100 g', '=100*(1-w_a)/M_w', 'mol', '', 'n_w', 'calc'),
        ('x acid', '=n_a/(n_a+n_w)', '-', '', 'x_a', 'res'), ('x water', '=n_w/(n_a+n_w)', '-', '', 'x_w', 'res'),
        ('C acid', '=w_a*rho/(M_a/1000)', 'mol/m3', 'ρ ωa / Ma', 'C_a', 'res'), ('C acid', '=C_a/1000', 'mol/L', '', None, 'calc')], fmt='0.0000')
b.check('x_a', 0.0322545); b.check('C_a', 1686.87); b.save()

# ---------------- Example 1.2
b = Book(CH, 'ex_1_2', 'Example 1.2 - Ammonia synthesis', 'N2 + 3 H2 = 2 NH3: stoichiometry, standard enthalpy and Gibbs energy, K at 298.15 K')
s = b.sheet('Solution', 'Example 1.2 - Ammonia synthesis', 'Formation data of NH3(g); change the stoichiometric coefficients to see (c).')
s.section('(a) stoichiometric coefficients and mass balance')
r0, r1 = s.table(['species', 'νi', 'Mi (g/mol)', 'νi Mi'], 3, [lambda i, r: ['N2', 'H2', 'NH3'][i], lambda i, r: [-1, -3, 2][i],
                 lambda i, r: [28.014, 2.016, 17.031][i], lambda i, r: '=B%d*C%d' % (r, r)], fmt='General')
s.rows([('ν̄ = Σ νi', '=SUM(B%d:B%d)' % (r0, r1), '-', '', 'nubar', 'res'), ('Σ νi Mi', '=SUM(D%d:D%d)' % (r0, r1), 'g/mol', 'must be 0', 'sumnuM', 'res')], head=False)
s.section('(b) N2 + 3 H2 = 2 NH3')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('T', 298.15, 'K', '', 'T_', 'in'),
        ('ΔHf° NH3', -46110, 'J/mol', 'Smith et al.', 'Hf', 'in'), ('ΔGf° NH3', -16400, 'J/mol', '', 'Gf', 'in'),
        ('ΔH°', '=B%d*Hf' % r1, 'J/mol', 'ν_NH3 ΔHf°', 'dH', 'res', '0'), ('ΔG°', '=B%d*Gf' % r1, 'J/mol', '', 'dG', 'res', '0'),
        ('K = exp(-ΔG°/RT)', '=EXP(-dG/(R_gas*T_))', '-', '', 'K_', 'res')], fmt='0.000E+00')
s.section('(c) 1/2 N2 + 3/2 H2 = NH3: all the coefficients divided by 2')
s.rows([('ΔH°', '=dH/2', 'J/mol', '', None, 'res', '0'), ('ΔG°', '=dG/2', 'J/mol', '', None, 'res', '0'),
        ('K', '=EXP(-dG/2/(R_gas*T_))', '-', '', 'K_half', 'res'), ('√K of (b)', '=SQRT(K_)', '-', 'same value', None, 'calc')], fmt='0.000E+00')
b.check('dH', -92220); b.check('dG', -32800); b.check('K_', 5.5789e5, 2e-3); b.check('K_half', 746.9, 2e-3); b.check('nubar', -2)
b.save()


# ---------------- element balance: rank, A nu, determinants
def stoich(fname, title, sub, sp, el, A, nu, rnames, minorA, minornu, checks_extra=None, thermo=None, extra=None):
    b = Book(CH, fname, title, sub, [('Solution', 'element matrix A, stoichiometric matrix ν, check A ν = 0; '
                                      'the rank is shown by a non-zero minor (determinant) of maximum order')])
    s = b.sheet('Solution', title, 'A: atoms of each element (rows) in each species (columns); ν: one column per reaction.')
    pa = matrix(s, A, el, sp, 'Element matrix A')
    pn = matrix(s, nu, sp, rnames, 'Stoichiometric matrix ν (species x reactions)')
    pc = matmul(s, pa, pn, len(el), len(sp), len(rnames), el, rnames, 'A ν (must be all zeros: the reactions conserve the elements)')
    rows = [('NC (species)', len(sp), '-', '', 'NC', 'in')]
    ri, ci = minorA
    rows += [('minor of A, columns ' + ', '.join(sp[j] for j in ci), det_formula(pa, ri, ci), '-', 'non-zero: rank A = %d' % len(ri), 'detA', 'res'),
             ('rank A', len(ri), '-', 'number of independent elements', 'rankA', 'calc'),
             ('NR max = NC − rank A', '=NC-rankA', '-', 'maximum number of independent reactions', 'NRmax', 'res')]
    ri, ci = minornu
    rows += [('minor of ν, rows ' + ', '.join(sp[i] for i in ri), det_formula(pn, ri, ci) if len(ri) > 1 else '=' + pn[ri[0], ci[0]], '-',
              'non-zero: rank ν = %d, the reactions are independent' % len(ri) if len(ri) == len(rnames) else 'rank ν = %d' % len(ri), 'detnu', 'res')]
    s.rows(rows)
    if extra: extra(b, s, pa, pn)
    if thermo: thermo(b, s, pn)
    for k, v in (checks_extra or {}).items(): b.check(k, v)
    b.save()


def thermo13(b, s, pn):
    sp = ['CH4', 'H2O', 'CO', 'CO2', 'H2']
    s.section('Thermochemistry at 298.15 K (Smith, Van Ness, Abbott)')
    r0, r1 = s.table(['species', 'ΔHf° (J/mol)', 'ΔGf° (J/mol)'], 5, [lambda i, r: sp[i], lambda i, r: [-74520, -241818, -110525, -393509, 0][i],
                     lambda i, r: [-50460, -228572, -137169, -394359, 0][i]], fmt='General')
    for r in range(r0, r1 + 1): s.ws.cell(r, 2).font = fBlue; s.ws.cell(r, 3).font = fBlue
    rows = [('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('T', 298.15, 'K', '', 'T_', 'in')]
    for j in range(2):
        dH = '=' + '+'.join('%s*B%d' % (pn[i, j], r0 + i) for i in range(5)); dG = '=' + '+'.join('%s*C%d' % (pn[i, j], r0 + i) for i in range(5))
        rows += [('ΔH°, R%d' % (j + 1), dH, 'J/mol', 'Σ νi ΔHf,i°', 'dH%d' % (j + 1), 'res', '0'), ('ΔG°, R%d' % (j + 1), dG, 'J/mol', '', 'dG%d' % (j + 1), 'res', '0'),
                 ('K, R%d' % (j + 1), '=EXP(-dG%d/(R_gas*T_))' % (j + 1), '-', '', 'K%d' % (j + 1), 'res')]
    s.rows(rows, fmt='0.000E+00')


stoich('ex_1_3', 'Example 1.3 - Independent reactions in methane steam reforming', 'Species CH4, H2O, CO, CO2, H2; elements C, H, O',
       ['CH4', 'H2O', 'CO', 'CO2', 'H2'], ['C', 'H', 'O'], [[1, 0, 1, 1, 0], [4, 2, 0, 0, 2], [0, 1, 1, 2, 0]],
       [[-1, 0], [-1, -1], [1, -1], [0, 1], [3, 1]], ['R1', 'R2'], ([0, 1, 2], [0, 1, 2]), ([2, 3], [0, 1]),
       dict(NRmax=2, detnu=1, dH1=205813, dG1=141863, K1=1.39732e-25, dH2=-41166, dG2=-28618, K2=1.03261e5), thermo13)
b = None
stoich('pr_1_3', 'Problem 1.3 - Combustion of propane', 'C3H8 + 5 O2 -> 3 CO2 + 4 H2O', ['C3H8', 'O2', 'CO2', 'H2O'], ['C', 'H', 'O'],
       [[3, 0, 1, 0], [8, 0, 0, 2], [0, 2, 2, 1]], [[-1], [-5], [3], [4]], ['R'], ([0, 1, 2], [0, 1, 2]), ([0], [0]), dict(NRmax=1),
       extra=lambda b, s, pa, pn: (b.check('sumnuM', 0.0001, 0.05), s.rows([
           ('M C3H8', 44.0956, 'g/mol', '', 'M_prop', 'in'), ('M O2', 31.9988, 'g/mol', '', 'M_oxy', 'in'), ('M CO2', 44.0095, 'g/mol', '', 'M_co2', 'in'),
           ('M H2O', 18.0153, 'g/mol', '', 'M_wat', 'in'),
           ('Σ νi Mi', '=%s*M_prop+%s*M_oxy+%s*M_co2+%s*M_wat' % tuple(pn[i, 0] for i in range(4)), 'g/mol', '0 within the rounding of M', 'sumnuM', 'res'),
           ('ν̄ = Σ νi', '=%s+%s+%s+%s' % tuple(pn[i, 0] for i in range(4)), '-', 'moles increase', 'nubar', 'res')], fmt='0.0000'),
           b.check('nubar', 1)))
stoich('pr_1_5', 'Problem 1.5 - Methanol synthesis', 'Species CO, CO2, H2, H2O, CH3OH; elements C, H, O', ['CO', 'CO2', 'H2', 'H2O', 'CH3OH'], ['C', 'H', 'O'],
       [[1, 1, 0, 0, 1], [0, 0, 2, 2, 4], [1, 2, 0, 1, 1]], [[-1, 1], [0, -1], [-2, -1], [0, 1], [1, 0]], ['R1', 'R2'],
       ([0, 1, 2], [0, 1, 2]), ([1, 4], [0, 1]), dict(NRmax=2))
stoich('pr_1_6', 'Problem 1.6 - Three reactions of steam reforming', 'R3 = R1 + R2: only two of the three reactions are independent',
       ['CH4', 'H2O', 'CO', 'CO2', 'H2'], ['C', 'H', 'O'], [[1, 0, 1, 1, 0], [4, 2, 0, 0, 2], [0, 1, 1, 2, 0]],
       [[-1, 0, -1], [-1, -1, -2], [1, -1, 0], [0, 1, 1], [3, 1, 4]], ['R1', 'R2', 'R3'], ([0, 1, 2], [0, 1, 2]), ([2, 3], [0, 1]), dict(NRmax=2),
       extra=lambda b, s, pa, pn: (s.rows([('3x3 minor of ν, rows CH4, H2O, CO', det_formula(pn, [0, 1, 2], [0, 1, 2]), '-', 'zero (every 3x3 minor is): rank ν = 2', 'det3', 'res'),
                                           ('R1 + R2 − R3, species CH4', '=%s+%s-%s' % (pn[0, 0], pn[0, 1], pn[0, 2]), '-', 'zero for every species: R3 = R1 + R2', None, 'calc')], head=False),
                                   b.check('det3', 0, 1)))


def inv17(b, s, pa, pn):
    pw = matrix(s, [[1, 1, 2, 0, 0], [1, 2, 4, 2, 0], [0, 0, 0, 0, 1]], ['N in NOx', 'O', 'N2'], ['NO', 'NO2', 'N2O4', 'O2', 'N2'], 'Invariants w (rows): w ν = 0')
    matmul(s, pw, pn, 3, 5, 2, ['N in NOx', 'O', 'N2'], ['R1', 'R2'], 'w ν (all zeros)')
    s.rows([('rank A without N2 (columns NO, NO2)', det_formula(pa, [0, 1], [0, 1]), '-', 'non-zero: rank 2; NR = 4 − 2 = 2 for the reacting species', 'detA2', 'res'),
            ('number of invariants', '=NC-2', '-', 'NC − rank ν', None, 'res')], head=False)


stoich('pr_1_7', 'Problem 1.7 - Nitrogen oxides', 'NO, NO2, N2O4, O2 and inert N2; 2 NO + O2 = 2 NO2, 2 NO2 = N2O4', ['NO', 'NO2', 'N2O4', 'O2', 'N2'], ['N', 'O'],
       [[1, 1, 2, 0, 2], [1, 2, 4, 2, 0]], [[-2, 0], [2, -2], [0, 1], [-1, 0], [0, 0]], ['R1', 'R2'], ([0, 1], [0, 1]), ([0, 2], [0, 1]), dict(NRmax=3),
       extra=inv17)

# ---------------- Problem 1.4
b = Book(CH, 'pr_1_4', 'Problem 1.4 - Oxidation of SO2', 'SO2 + 1/2 O2 = SO3 at 298.15 K, data of Appendix A1; effect of the way the reaction is written')
s = b.sheet('Solution', 'Problem 1.4 - SO2 + 1/2 O2 = SO3', 'Formation data in kJ/mol (Appendix A1).')
s.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('T', 298.15, 'K', '', 'T_', 'in'),
        ('ΔHf° SO2', -296.84, 'kJ/mol', '', 'H_SO2', 'in'), ('ΔHf° SO3', -395.72, 'kJ/mol', '', 'H_SO3', 'in'),
        ('ΔGf° SO2', -300.12, 'kJ/mol', '', 'G_SO2', 'in'), ('ΔGf° SO3', -370.95, 'kJ/mol', '', 'G_SO3', 'in'),
        ('ΔH°', '=H_SO3-H_SO2', 'kJ/mol', 'O2 is an element: ΔHf° = 0', 'dH', 'res'), ('ΔG°', '=G_SO3-G_SO2', 'kJ/mol', '', 'dG', 'res'),
        ('K', '=EXP(-dG*1000/(R_gas*T_))', '-', '', 'K_', 'res'),
        ('ΔH°, 2 SO2 + O2 = 2 SO3', '=2*dH', 'kJ/mol', 'doubled', None, 'res'), ('ΔG°, 2 SO2 + O2 = 2 SO3', '=2*dG', 'kJ/mol', '', None, 'res'),
        ('K, 2 SO2 + O2 = 2 SO3', '=EXP(-2*dG*1000/(R_gas*T_))', '-', '= K²', 'K2', 'res')], fmt='0.000E+00')
b.check('dH', -98.88); b.check('dG', -70.83); b.check('K_', 2.568e12, 2e-3); b.check('K2', 6.594e24, 4e-3); b.save()
print('chapter 1 done')
