"""Excel workbooks of Chapter 2 (examples 2.1-2.8, problems 2.1-2.12; 2.7, 2.11, 2.13 are derivations)."""
from xl_common import *
from scipy.optimize import brentq
import numpy as np

CH = 'ch02'


def species_table(s, sp, nu, n0, xi_name, flow=False):
    """n_i = n_i0 + nu_i xi, totals and mole fractions; returns (r0, r1, total row)"""
    u = 'mol/s' if flow else 'mol'
    r0, r1 = s.table(['species', 'νi', 'ni0 (%s)' % u, 'ni (%s)' % u, 'xi', 'Xi'], len(sp), [
        lambda i, r: sp[i], lambda i, r: nu[i], lambda i, r: n0[i], lambda i, r: '=C%d+B%d*%s' % (r, r, xi_name),
        lambda i, r: '=D%d/D%d' % (r, r1_[0]), lambda i, r: '=IF(AND(B%d<0,C%d>0),(C%d-D%d)/C%d,"")' % (r, r, r, r, r)],
        fmt=['General', 'General', '0.000', '0.0000', '0.0000', '0.0000'])
    return r0, r1


r1_ = [0]


def sptab(s, sp, nu, n0, xi_name, flow=False):
    r1_[0] = s.r + 1 + len(sp)            # row of the totals (header + data rows)
    r0, r1 = species_table(s, sp, nu, n0, xi_name, flow)
    for r in range(r0, r1 + 1): s.ws.cell(r, 2).font = fBlue; s.ws.cell(r, 3).font = fBlue
    rt = r1 + 1
    s.ws.cell(rt, 1, 'total').font = fB
    for c in (2, 3, 4, 5):
        L = 'BCDE'[c - 2]; s.ws.cell(rt, c, '=SUM(%s%d:%s%d)' % (L, r0, L, r1)).font = fB; s.ws.cell(rt, c).border = BOX
        s.ws.cell(rt, c).number_format = '0.0000'
    s.r = rt + 2
    return r0, r1, rt


# ---------------- Example 2.1
b = Book(CH, 'ex_2_1', 'Example 2.1 - Extent of reaction', 'N2 + 3 H2 = 2 NH3, feed 1 mol N2, 2.5 mol H2, 0.5 mol Ar')
s = b.sheet('Solution', 'Example 2.1 - N2 + 3 H2 = 2 NH3', 'Change ξ (blue) and see the composition; ξmax is set by the limiting reactant.')
pos = s.rows([('ξ', 0.5, 'mol', 'extent of reaction', 'xi', 'in')])
r0, r1, rt = sptab(s, ['N2', 'H2', 'NH3', 'Ar'], [-1, -3, 2, 0], [1, 2.5, 0, 0.5], 'xi')
s.rows([('ξmax', '=MIN(C%d/-B%d,C%d/-B%d)' % (r0, r0, r0 + 1, r0 + 1), 'mol', 'min of ni0/(−νi) over the reactants: H2 limiting', 'ximax', 'res'),
        ('ξ/ξmax', '=xi/ximax', '-', 'conversion of the limiting reactant', None, 'res'),
        ('n total, check', '=C%d+B%d*xi' % (rt, rt), 'mol', 'n0 + ν̄ ξ', None, 'calc')], fmt='0.0000')
b.check('ximax', 2.5 / 3); b.check("'Solution'!D%d" % rt, 3.0); b.check("'Solution'!E%d" % (r0 + 2), 1 / 3); b.check("'Solution'!F%d" % (r0 + 1), 0.6)
b.save()


# ---------------- Problems 2.1 and 2.2 (same system)
def so2(fname, title):
    b = Book(CH, fname, title, '2 SO2 + O2 = 2 SO3, feed 2 mol SO2, 3 mol O2, 1 mol SO3')
    s = b.sheet('Solution', title, 'ξ can be negative (SO3 decomposes): ξmin < ξ < ξmax.')
    s.rows([('ξ', 0.8, 'mol', 'extent of reaction', 'xi', 'in')])
    r0, r1, rt = sptab(s, ['SO2', 'O2', 'SO3'], [-2, -1, 2], [2, 3, 1], 'xi')
    s.rows([('ξmax', '=MIN(C%d/-B%d,C%d/-B%d)' % (r0, r0, r0 + 1, r0 + 1), 'mol', 'SO2 limiting', 'ximax', 'res'),
            ('ξmin', '=-C%d/B%d' % (r0 + 2, r0 + 2), 'mol', 'all the SO3 decomposed', 'ximin', 'res'),
            ('n total', '=6-xi', 'mol', 'ν̄ = −1', None, 'calc'), ('ξ/ξmax', '=xi/ximax', '-', '', None, 'res')], fmt='0.0000')
    b.check('ximax', 1); b.check('ximin', -0.5); b.check("'Solution'!E%d" % r0, 0.4 / 5.2); b.check("'Solution'!F%d" % (r0 + 1), 0.8 / 3)
    b.save()


so2('pr_2_1', 'Problem 2.1 - Limits of the extent of reaction')
so2('pr_2_2', 'Problem 2.2 - Composition as a function of the extent')

# ---------------- Example 2.2
b = Book(CH, 'ex_2_2', 'Example 2.2 - Steam reformer', 'CH4 + H2O = CO + 3 H2 (1), CO + H2O = CO2 + H2 (2); feed 1 CH4 : 3 H2O; outlet x_CH4 = x_CO2 = 0.0556')
s = b.sheet('Solution', 'Example 2.2 - Extents from the outlet composition', 'x_CH4 = (1 − ξ1)/(4 + 2ξ1) solved for ξ1; then ξ2 = x_CO2 n_tot.')
s.rows([('x CH4 (outlet)', 0.0556, '-', 'measured', 'yCH4', 'in'), ('x CO2 (outlet)', 0.0556, '-', 'measured', 'yCO2', 'in'),
        ('ξ1', '=(1-4*yCH4)/(1+2*yCH4)', 'mol/s', 'from (1 − ξ1)/(4 + 2ξ1) = x_CH4', 'xi1', 'res'), ('n total', '=4+2*xi1', 'mol/s', '', 'ntot', 'calc'),
        ('ξ2', '=yCO2*ntot', 'mol/s', '', 'xi2', 'res')], fmt='0.0000')
s.section('Outlet flows (per mol/s of CH4 fed), with the extents of the text rounded to 0.70 and 0.30')
s.rows([('ξ1 used', '=ROUND(xi1,2)', 'mol/s', '', 'x1', 'calc'), ('ξ2 used', '=ROUND(xi2,2)', 'mol/s', '', 'x2', 'calc')], head=False, fmt='0.00')
sp = ['CH4', 'H2O', 'CO', 'CO2', 'H2']; n0 = [1, 3, 0, 0, 0]; nu1 = [-1, -1, 1, 0, 3]; nu2 = [0, -1, -1, 1, 1]
r0, r1 = s.table(['species', 'ν1', 'ν2', 'ni0', 'ni', 'C atoms', 'H atoms', 'O atoms'], 5, [
    lambda i, r: sp[i], lambda i, r: nu1[i], lambda i, r: nu2[i], lambda i, r: n0[i], lambda i, r: '=D%d+B%d*x1+C%d*x2' % (r, r, r),
    lambda i, r: '=E%d*%d' % (r, [1, 0, 1, 1, 0][i]), lambda i, r: '=E%d*%d' % (r, [4, 2, 0, 0, 2][i]), lambda i, r: '=E%d*%d' % (r, [0, 1, 1, 2, 0][i])],
    fmt=['General', 'General', 'General', 'General', '0.00', '0.00', '0.00', '0.00'])
s.rows([('C balance', '=SUM(F%d:F%d)' % (r0, r1), 'mol/s', 'fed: 1', 'Cb', 'res', '0.00'), ('H balance', '=SUM(G%d:G%d)' % (r0, r1), 'mol/s', 'fed: 4 + 6 = 10', 'Hb', 'res', '0.00'),
        ('O balance', '=SUM(H%d:H%d)' % (r0, r1), 'mol/s', 'fed: 3', 'Ob', 'res', '0.00'),
        ('X CH4', '=x1', '-', '', None, 'res', '0.000'), ('X H2O', '=(x1+x2)/3', '-', 'sum of the partial conversions', None, 'res', '0.000'),
        ('CO2 per CH4 converted', '=x2/x1', '-', '', None, 'calc', '0.00'), ('H2 per CH4 converted', '=E%d/x1' % r1, '-', '', None, 'calc', '0.00')], fmt='0.000')
x1 = (1 - 4 * 0.0556) / (1 + 2 * 0.0556)
b.check('xi1', x1); b.check('xi2', 0.0556 * (4 + 2 * x1)); b.check('Cb', 1); b.check('Hb', 10); b.check('Ob', 3)
b.save()


# ---------------- Example 2.3 and Problem 2.3: water-gas shift equilibrium, Goal Seek
def wgs(fname, title, sub, n0, K):
    b = Book(CH, fname, title, sub, [('Solution', 'Goal Seek: Set cell (residual) To value 0 By changing cell ξe (yellow)')])
    s = b.sheet('Solution', title, 'CO + H2O = CO2 + H2, Δν = 0: K = x_CO2 x_H2 / (x_CO x_H2O) = n_CO2 n_H2 / (n_CO n_H2O).')
    f = lambda x: (n0[2] + x) * (n0[3] + x) / ((n0[0] - x) * (n0[1] - x)) - K
    xe = brentq(f, 1e-12, min(n0[0], n0[1]) - 1e-12)
    s.rows([('K', K, '-', 'at 1100 K', 'K_', 'in'), ('n0 CO', n0[0], 'mol', '', 'n_CO', 'in'), ('n0 H2O', n0[1], 'mol', '', 'n_H2O', 'in'),
            ('n0 CO2', n0[2], 'mol', '', 'n_CO2', 'in'), ('n0 H2', n0[3], 'mol', '', 'n_H2', 'in'),
            ('ξe', round(xe, 10), 'mol', 'Goal Seek variable (start from 0.5)', 'xi_e', 'goal'),
            ('residual', '=(n_CO2+xi_e)*(n_H2+xi_e)/((n_CO-xi_e)*(n_H2O-xi_e))-K_', '-', 'must be 0', 'res_', 'res'),
            ('X CO', '=xi_e/n_CO', '-', '', 'X_CO', 'res'), ('X H2O', '=xi_e/n_H2O', '-', '', 'X_H2O', 'res')], fmt='0.0000')
    b.check('xi_e', xe); b.check('res_', 0, 1e-6)
    return b, s


b, s = wgs('ex_2_3', 'Example 2.3 - Water-gas shift equilibrium', '(a) 1 mol CO + 1 mol H2O; (b) 1 mol CO + 2 mol H2O; K = 1', [1, 1, 0, 0], 1.0)
s.section('(b) feed of 1 mol CO and 2 mol H2O: solved with the quadratic formula')
s.rows([('n0 H2O, case (b)', 2, 'mol', '', 'nW_b', 'in'),
        ('ξe, case (b)', '=((1+nW_b)-SQRT((1+nW_b)^2-4*(1-K_)*nW_b))/(2*(1-K_)+(K_=1)*1E-300)', 'mol', 'only for K ≠ 1', None, 'calc'),
        ('ξe, case (b), K = 1', '=nW_b/(1+nW_b)', 'mol', 'ξ² = (1 − ξ)(nW − ξ) gives ξ = nW/(1 + nW)', 'xi_b', 'res'),
        ('X CO', '=xi_b', '-', '', None, 'res'), ('X H2O', '=xi_b/nW_b', '-', '', None, 'res')], fmt='0.0000')
b.check('xi_b', 2 / 3); b.save()
b, s = wgs('pr_2_3', 'Problem 2.3 - Water-gas shift with CO2 in the feed', 'Feed 1 mol CO, 1 mol H2O, 1 mol CO2; K = 1', [1, 1, 1, 0], 1.0)
b.save()

# ---------------- Problem 2.4: ammonia equilibrium at three pressures
b = Book(CH, 'pr_2_4', 'Problem 2.4 - Ammonia equilibrium and pressure', 'N2 + 3 H2 = 2 NH3, stoichiometric feed, K = 1.5e-5, p0 = 1 bar',
         [('Solution', 'one column per pressure; Goal Seek on each residual (row "residual") by changing ξe (yellow)')])
s = b.sheet('Solution', 'Problem 2.4 - N2 + 3 H2 = 2 NH3', 'K = (2ξ)² (4 − 2ξ)² / [(1 − ξ)(3 − 3ξ)³ (p/p0)²]')
s.rows([('K', 1.5e-5, '-', '', 'K_', 'in')])
s.header(['', 'p = 100 bar', 'p = 200 bar', 'p = 300 bar'])
r = s.r; ws = s.ws
lab = ['p (bar)', 'ξe (mol)', 'residual', 'X', 'y NH3']
for i, l in enumerate(lab): ws.cell(r + i, 1, l).font = fN
for j, p in enumerate((100, 200, 300)):
    c = 'BCD'[j]
    xe = brentq(lambda x: (2 * x)**2 * (4 - 2 * x)**2 / ((1 - x) * (3 - 3 * x)**3) / p**2 - 1.5e-5, 1e-9, 1 - 1e-9)
    vals = [p, round(xe, 10), '=(2*{0}{1})^2*(4-2*{0}{1})^2/((1-{0}{1})*(3-3*{0}{1})^3)/{0}{2}^2-K_'.format(c, r + 1, r),
            '={0}{1}'.format(c, r + 1), '=2*{0}{1}/(4-2*{0}{1})'.format(c, r + 1)]
    for i, v in enumerate(vals):
        cc = ws.cell(r + i, 2 + j, v); cc.border = BOX; cc.number_format = '0.0000'; cc.font = fN
    ws.cell(r, 2 + j).font = fBlue; ws.cell(r + 1, 2 + j).fill = YEL; ws.cell(r + 1, 2 + j).font = fBlue
    ws.cell(r + 4, 2 + j).fill = RES; ws.cell(r + 2, 2 + j).number_format = '0.0E+00'
    b.check("'Solution'!%s%d" % (c, r + 4), 2 * xe / (4 - 2 * xe)); b.check("'Solution'!%s%d" % (c, r + 2), 0, 1)
s.widths({'B': 15, 'C': 15, 'D': 15}); b.save()

# ---------------- rates: Examples 2.4, 2.5, 2.6, Problems 2.5, 2.9, 2.10
b = Book(CH, 'ex_2_4', 'Example 2.4 - Rates of the species', 'N2 + 3 H2 = 2 NH3 in a 2 m3 reactor, −r_H2 = 0.6 mol/(m3 s)')
s = b.sheet('Solution', 'Example 2.4 - r = ri/νi', '')
s.rows([('−r H2', 0.6, 'mol/(m3 s)', '', 'rH2', 'in'), ('V', 2, 'm3', '', 'V_', 'in'), ('r = r_H2/ν_H2', '=rH2/3', 'mol/(m3 s)', '', 'r_', 'res'),
        ('r N2', '=-r_', 'mol/(m3 s)', 'ν = −1', None, 'res'), ('r NH3', '=2*r_', 'mol/(m3 s)', 'ν = 2', None, 'res'),
        ('dξ/dt = r V', '=r_*V_', 'mol/s', '', 'dxi', 'res'), ('dn_NH3/dt', '=2*r_*V_', 'mol/s', '', None, 'res'),
        ('r, reaction written as 1/2 N2 + 3/2 H2 = NH3', '=rH2/1.5', 'mol/(m3 s)', 'r depends on how the reaction is written', 'r_half', 'res')], fmt='0.000')
b.check('r_', 0.2); b.check('dxi', 0.4); b.check('r_half', 0.4); b.save()

b = Book(CH, 'ex_2_5', 'Example 2.5 - Rate of reaction in a rocket engine', '2 H2 + O2 = 2 H2O; 108 kg/s of water from a chamber 0.60 m in diameter and 0.75 m long')
s = b.sheet('Solution', 'Example 2.5 - Rocket engine', '')
s.rows([('water produced', 108, 'kg/s', '', 'mass_water', 'in'), ('M H2O', 0.018, 'kg/mol', '', 'M_water', 'in'), ('D', 0.60, 'm', '', 'D_', 'in'), ('L', 0.75, 'm', '', 'L_', 'in'),
        ('ΔHr (per mol H2O)', 242000, 'J/mol', '', 'dH', 'in'),
        ('dξ/dt', '=mass_water/M_water', 'mol/s', 'H2 + 1/2 O2 = H2O: one mol of reaction per mol of water', 'xidot', 'res'),
        ('V', '=PI()*D_^2/4*L_', 'm3', '', 'V_', 'calc'), ('r', '=xidot/V_', 'mol/(m3 s)', '', 'r_', 'res'), ('−r O2', '=r_/2', 'mol/(m3 s)', '', None, 'res'),
        ('heat released per unit volume', '=dH*r_', 'W/m3', '', 'q_', 'res')], fmt='0.000E+00')
b.check('xidot', 6000); b.check('r_', 6000 / (np.pi * 0.36 / 4 * 0.75)); b.save()

b = Book(CH, 'ex_2_6', 'Example 2.6 - Metabolic rate of the human body', 'Glucose oxidation, C6H12O6 + 6 O2 = 6 CO2 + 6 H2O; 6000 kJ/day, body volume 75 L')
s = b.sheet('Solution', 'Example 2.6 - Metabolic rate', '')
s.rows([('energy', 6000, 'kJ/day', '', 'Ed', 'in'), ('heat of combustion of glucose', 2816, 'kJ/mol', '', 'Hc', 'in'), ('body volume', 75, 'L', '', 'VL', 'in'),
        ('glucose burnt', '=Ed/Hc', 'mol/day', '', 'ng', 'calc'), ('dξ/dt', '=ng/86400', 'mol/s', '', 'xidot', 'res', '0.000E+00'),
        ('r', '=xidot/(VL/1000)', 'mol/(m3 s)', '', 'r_', 'res', '0.000E+00'), ('−r O2', '=6*r_', 'mol/(m3 s)', '', 'rO2', 'res', '0.000E+00'),
        ('power', '=Ed*1000/86400', 'W', '', 'P_', 'res', '0.0'), ('power per unit volume', '=P_/(VL/1000)', 'W/m3', '', None, 'res', '0')], fmt='0.000')
b.check('rO2', 6 * 6000 / 2816 / 86400 / 0.075); b.save()

b = Book(CH, 'pr_2_5', 'Problem 2.5 - Rates in 2 A -> B', 'V = 0.5 m3, −rA = 0.2 mol/(m3 s)')
s = b.sheet('Solution', 'Problem 2.5', '')
s.rows([('−rA', 0.2, 'mol/(m3 s)', '', 'rA', 'in'), ('V', 0.5, 'm3', '', 'V_', 'in'), ('r = rA/νA', '=rA/2', 'mol/(m3 s)', 'νA = −2', 'r_', 'res'),
        ('rB', '=r_', 'mol/(m3 s)', 'νB = 1', None, 'res'), ('dξ/dt', '=r_*V_', 'mol/s', '', 'dxi', 'res'), ('dnB/dt', '=r_*V_', 'mol/s', '', None, 'res')], fmt='0.000')
b.check('r_', 0.1); b.check('dxi', 0.05); b.save()

b = Book(CH, 'pr_2_9', 'Problem 2.9 - Household boiler', '1.2 m3/h of methane (15 °C, 1 atm) burnt in a 2 L combustion chamber')
s = b.sheet('Solution', 'Problem 2.9', '')
s.rows([('gas flow', 1.2, 'm3/h', '', 'Qv', 'in'), ('p', 101325, 'Pa', '', 'p_', 'in'), ('T', 288.15, 'K', '', 'T_', 'in'), ('V', 0.002, 'm3', '', 'V_', 'in'),
        ('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('methane burnt = dξ/dt', '=p_*Qv/3600/(R_gas*T_)', 'mol/s', '', 'nd', 'res'),
        ('r', '=nd/V_', 'mol/(m3 s)', '', 'r_', 'res')], fmt='0.0000')
b.check('r_', 101325 * 1.2 / 3600 / (8.314 * 288.15) / 0.002); b.save()

b = Book(CH, 'pr_2_10', 'Problem 2.10 - Oxygen consumption of a waste-water basin', '2 t/day of O2 in a 5000 m3 basin, compared with the human body of Example 2.6')
s = b.sheet('Solution', 'Problem 2.10', '')
s.rows([('O2 consumed', 2e6, 'g/day', '', 'mO2', 'in'), ('M O2', 31.9988, 'g/mol', '', 'M_', 'in'), ('V', 5000, 'm3', '', 'V_', 'in'),
        ('−r O2', '=mO2/M_/86400/V_', 'mol/(m3 s)', '', 'rO2', 'res', '0.00E+00'), ('−r O2, human body (Ex. 2.6)', 2.0e-3, 'mol/(m3 s)', '', 'rH', 'in'),
        ('ratio body / basin', '=rH/rO2', '-', '', None, 'res', '0')], fmt='0.000')
b.check('rO2', 2e6 / 31.9988 / 86400 / 5000); b.save()

# ---------------- Problem 2.6
b = Book(CH, 'pr_2_6', 'Problem 2.6 - Steam reformer with given extents', 'Feed 1 CH4 : 3 H2O, ξ1 = 0.9 and ξ2 = 0.5 mol/s')
s = b.sheet('Solution', 'Problem 2.6', 'All the flows must be ≥ 0 for the extents to be admissible.')
s.rows([('ξ1', 0.9, 'mol/s', '', 'x1', 'in'), ('ξ2', 0.5, 'mol/s', '', 'x2', 'in')])
r0, r1 = s.table(['species', 'ν1', 'ν2', 'ni0', 'ni', 'yi', 'admissible'], 5, [
    lambda i, r: sp[i], lambda i, r: nu1[i], lambda i, r: nu2[i], lambda i, r: n0[i], lambda i, r: '=D%d+B%d*x1+C%d*x2' % (r, r, r),
    lambda i, r: '=E%d/SUM($E$%d:$E$%d)' % (r, r0_, r0_ + 4), lambda i, r: '=IF(E%d>=0,"yes","NO")' % r], fmt=['General'] * 4 + ['0.00', '0.000', 'General']) if (r0_ := s.r + 1) else None
s.rows([('total', '=SUM(E%d:E%d)' % (r0, r1), 'mol/s', '', 'nt', 'res'), ('H2 per CH4 fed', '=E%d' % r1, '-', '', None, 'res')], fmt='0.00', head=False)
b.check('nt', 5.8); b.check("'Solution'!F%d" % r1, 3.2 / 5.8); b.save()

# ---------------- Example 2.7 and Problem 2.8: counting
b = Book(CH, 'ex_2_7', 'Example 2.7 - How many balance equations', 'Reactor with NC = 5 species and NR = 2 independent reactions')
s = b.sheet('Solution', 'Example 2.7 - Counting the equations', '')
s.rows([('NC', 5, '-', 'species', 'NC', 'in'), ('NR', 2, '-', 'independent reactions', 'NR', 'in'),
        ('balances on the extents', '=NR', '-', 'one ODE per reaction', 'nb', 'res'), ('stoichiometric relations', '=NC-NR', '-', 'algebraic, ni from the extents', 'ns', 'res'),
        ('energy balance', 1, '-', '', None, 'calc'), ('momentum balance', 1, '-', 'if the pressure changes', None, 'calc')])
b.check('nb', 2); b.check('ns', 3); b.save()

b = Book(CH, 'pr_2_8', 'Problem 2.8 - Ethylene hydration with ether formation', 'Species C2H4, H2O, EtOH, Et2O; elements C, H, O')
s = b.sheet('Solution', 'Problem 2.8 - Number of independent reactions', 'The rank of A is 2: the 3x3 minors are zero and a 2x2 minor is not.')
pa = matrix(s, [[2, 0, 2, 4], [4, 2, 6, 10], [0, 1, 1, 1]], ['C', 'H', 'O'], ['C2H4', 'H2O', 'EtOH', 'Et2O'], 'Element matrix A')
s.rows([('3x3 minor, columns C2H4, H2O, EtOH', det_formula(pa, [0, 1, 2], [0, 1, 2]), '-', 'zero', 'd3a', 'res'),
        ('3x3 minor, columns C2H4, H2O, Et2O', det_formula(pa, [0, 1, 2], [0, 1, 3]), '-', 'zero', 'd3b', 'res'),
        ('2x2 minor, rows C, O, columns C2H4, H2O', det_formula(pa, [0, 2], [0, 1]), '-', 'non-zero: rank A = 2', 'd2', 'res'),
        ('NR max = NC − rank A', '=4-2', '-', 'the two reactions are independent: NR = 2', 'NRmax', 'res')])
b.check('d3a', 0, 1); b.check('d3b', 0, 1); b.check('d2', 2); b.save()

# ---------------- Example 2.8 and Problem 2.12: SO2 converter
def converter(fname, title, sub):
    b = Book(CH, fname, title, sub, [('Solution', 'enthalpies referred to the elements at 25 °C: H = ΔHf° + cp (T − 25), mean cp in each range')])
    s = b.sheet('Solution', title, 'SO2 + 1/2 O2 = SO3, 95% conversion of SO2; inlet 440 °C.')
    pos = s.rows([('conversion of SO2', 0.95, '-', '', 'X_', 'in'), ('T in', 440, '°C', '', 'Tin', 'in'), ('T out', 510, '°C', 'Example 2.8; result in Problem 2.12', 'Tout', 'in'),
                  ('ξ', 0, 'mol/s', '', 'xi', 'calc')], fmt='0.00')
    spx = ['SO2', 'SO3', 'O2', 'N2']; nu = [-1, 1, -0.5, 0]; Hf = [-296900, -395200, 0, 0]
    cpi = [46.23, 0, 31.17, 29.79]; cpo = [47.03, 66.40, 31.51, 30.00]; n0 = [7.80, 0, 10.80, 81.40]
    r0, r1 = s.table(['species', 'νi', 'ni0 (mol/s)', 'ΔHf° (J/mol)', 'cp 25-440 °C', 'cp 25-510 °C', 'ni (mol/s)', 'ni0 Hi0 (W)', 'ni Hi (W)', 'ni cp,i (W/K)'], 4, [
        lambda i, r: spx[i], lambda i, r: nu[i], lambda i, r: n0[i], lambda i, r: Hf[i], lambda i, r: cpi[i], lambda i, r: cpo[i],
        lambda i, r: '=C%d+B%d*xi' % (r, r), lambda i, r: '=C%d*(D%d+E%d*(Tin-25))' % (r, r, r), lambda i, r: '=G%d*(D%d+F%d*(Tout-25))' % (r, r, r),
        lambda i, r: '=G%d*F%d' % (r, r)], fmt=['General', 'General', '0.00', '0', '0.00', '0.00', '0.000', '0', '0', '0.0'])
    for r in range(r0, r1 + 1):
        for c in range(2, 7): s.ws.cell(r, c).font = fBlue
    rt = r1 + 1; s.ws.cell(rt, 1, 'total').font = fB
    for c in 'CGHIJ':
        cc = s.ws['%s%d' % (c, rt)]; cc.value = '=SUM(%s%d:%s%d)' % (c, r0, c, r1); cc.font = fB; cc.border = BOX; cc.number_format = '0.0'
    s.r = rt + 2
    s.ws.cell(pos['xi'], 2).value = '=X_*C%d' % r0
    b.pos = pos
    return b, s, r0, r1, rt


b, s, r0, r1, rt = converter('ex_2_8', 'Example 2.8 - Energy balance of an SO2 converter', 'Heat to be removed to keep the outlet at 510 °C')
s.rows([('Q = Σ ni Hi − Σ ni0 Hi0', '=I%d-H%d' % (rt, rt), 'W', 'negative: heat removed', 'Q_', 'res', '0'),
        ('ΔHr at 25 °C', '=SUMPRODUCT(B%d:B%d,D%d:D%d)' % (r0, r1, r0, r1), 'J/mol', 'Σ νi ΔHf,i°', 'dHr', 'res', '0'),
        ('Σ ni cp,i (Tout − 25)', '=J%d*(Tout-25)' % rt, 'W', 'extent form of the balance', 's1', 'calc', '0'),
        ('Σ ni0 cp,i (Tin − 25)', '=SUMPRODUCT(C%d:C%d,E%d:E%d)*(Tin-25)' % (r0, r1, r0, r1), 'W', '', 's0', 'calc', '0'),
        ('Q, extent form', '=s1-s0+xi*dHr', 'W', 'same value', 'Q2', 'res', '0')], fmt='0.00')
b.check('Q_', -1.1e6, 0.5); b.check('dHr', -98300)
import numpy as _n
Hf = _n.array([-296.9, -395.2, 0, 0]) * 1e3; cpi = _n.array([46.23, 0, 31.17, 29.79]); cpo = _n.array([47.03, 66.40, 31.51, 30.00])
n0 = _n.array([7.80, 0, 10.80, 81.40]); nuS = _n.array([-1, 1, -0.5, 0]); n = n0 + nuS * 0.95 * 7.8
Q = (n * (Hf + cpo * 485)).sum() - (n0 * (Hf + cpi * 415)).sum()
b.checks['Q_'] = (float(Q), 1e-3); b.check('Q2', Q); b.save()

# Problem 2.12: adiabatic outlet temperature, then equilibrium conversion with K(T) from Appendix A1 (Aly-Lee)
b, s, r0, r1, rt = converter('pr_2_12', 'Problem 2.12 - Adiabatic SO2 converter', 'Outlet temperature with Q = 0 (data of Example 2.8), and equilibrium conversion')
Tad = 25 + ((n0 * (Hf + cpi * 415)).sum() - (n * Hf).sum()) / (n * cpo).sum()
s.ws.cell(b.pos['Tout'], 2).value = '=Tad'; s.ws.cell(b.pos['Tout'], 2).font = fN; s.ws.cell(b.pos['Tout'], 4).value = 'adiabatic: from the balance below'     # T out of the table = adiabatic temperature
s.rows([('Σ ni0 Hi0', '=H%d' % rt, 'W', '', 'H0', 'calc', '0'), ('Σ ni ΔHf,i°', '=SUMPRODUCT(G%d:G%d,D%d:D%d)' % (r0, r1, r0, r1), 'W', '', 'nHf', 'calc', '0'),
        ('Σ ni cp,i', '=J%d' % rt, 'W/K', '', 'ncp', 'calc', '0.0'), ('T out, adiabatic', '=25+(H0-nHf)/ncp', '°C', 'Q = 0', 'Tad', 'res', '0.0'),
        ('T out, adiabatic', '=Tad+273.15', 'K', '', 'TadK', 'res', '0.0')], fmt='0.00')
b.check('Tad', Tad)
# equilibrium constant from Aly-Lee cp
s2 = b.sheet('Equilibrium', 'Equilibrium conversion at 1 bar, K(T) from Appendix A1', 'Goal Seek on each residual by changing Xe (yellow). '
             'H(T) = ΔHf° + ∫cp dT and S(T) = S° + ∫cp/T dT with the Aly-Lee cp.')
D = [('SO2', -1, -296.84, -300.12, 248.1, (33.375, 25.864, 932.8, 10.88, 423.7)), ('O2', -0.5, 0, 0, 205.147, (29.103, 10.04, 2526.5, 9.356, 1153.8)),
     ('SO3', 1, -395.72, -370.95, 256.51, (33.408, 49.677, 873.22, 28.563, 393.74))]
rr0, rr1 = s2.table(['species', 'νi', 'ΔHf° (kJ/mol)', 'ΔGf° (kJ/mol)', 'S° (J/mol K)', 'C1', 'C2', 'C3', 'C4', 'C5'], 3,
                    [lambda i, r, k=k: D[i][k] for k in range(5)] + [lambda i, r, k=k: D[i][5][k] for k in range(5)], fmt='General')
for r in range(rr0, rr1 + 1):
    for c in range(2, 11): s2.ws.cell(r, c).font = fBlue
s2.rows([('R', 8.314, 'J/(mol K)', '', 'R_gas', 'in'), ('T0', 298.15, 'K', '', 'T0', 'in'), ('p', 1, 'bar', '', 'p_', 'in')])


def Hint(r, T):
    return '(F{r}*{T}+G{r}*H{r}/TANH(H{r}/{T})-I{r}*J{r}*TANH(J{r}/{T}))'.format(r=r, T=T)


def Sint(r, T):
    return ('(F{r}*LN({T})+G{r}*((H{r}/{T})/TANH(H{r}/{T})-LN(SINH(H{r}/{T})))-I{r}*((J{r}/{T})*TANH(J{r}/{T})-LN(COSH(J{r}/{T}))))').format(r=r, T=T)


def dG(T):
    terms = []
    for r in range(rr0, rr1 + 1):
        H = '(C{r}*1000+{a}-{b})'.format(r=r, a=Hint(r, T), b=Hint(r, 'T0'))
        S = '(E{r}+{a}-{b})'.format(r=r, a=Sint(r, T), b=Sint(r, 'T0'))
        terms.append('B{r}*({H}-{T}*{S})'.format(r=r, H=H, T=T, S=S))
    return '+'.join(terms)


def Kf(TK):
    return np.exp(-sum(v * (H(c, h, TK) - TK * S(c, s0, TK)) for _, v, h, g, s0, c in D) / (8.314 * TK))


def H(c, h, T):
    C1, C2, C3, C4, C5 = c; f = lambda T: C1 * T + C2 * C3 / np.tanh(C3 / T) - C4 * C5 * np.tanh(C5 / T); return h * 1e3 + f(T) - f(298.15)


def S(c, s0, T):
    C1, C2, C3, C4, C5 = c
    f = lambda T: C1 * np.log(T) + C2 * ((C3 / T) / np.tanh(C3 / T) - np.log(np.sinh(C3 / T))) - C4 * ((C5 / T) * np.tanh(C5 / T) - np.log(np.cosh(C5 / T)))
    return s0 + f(T) - f(298.15)


s2.header(['', 'T adiabatic', 'T = 510 °C'])
r = s2.r; ws = s2.ws
for i, l in enumerate(['T (K)', 'ΔG° (J/mol)', 'K', 'Xe', 'residual']): ws.cell(r + i, 1, l).font = fN
for j, (Tcell, TK) in enumerate((('TadK', Tad + 273.15), (783.15, 783.15))):
    c = 'BC'[j]; K = Kf(TK)
    Xe = brentq(lambda x: x / (1 - x) - K * np.sqrt((10.80 - 3.9 * x) / (100 - 3.9 * x)), 1e-9, 1 - 1e-9)
    vals = ['=%s' % Tcell if isinstance(Tcell, str) else Tcell, '=' + dG('%s%d' % (c, r)), '=EXP(-{0}{1}/(R_gas*{0}{2}))'.format(c, r + 1, r), round(Xe, 10),
            '={0}{1}/(1-{0}{1})-{0}{2}*SQRT((10.8-3.9*{0}{1})/(100-3.9*{0}{1})*p_)'.format(c, r + 3, r + 2)]
    for i, v in enumerate(vals):
        cc = ws.cell(r + i, 2 + j, v); cc.border = BOX; cc.font = fN; cc.number_format = ['0.00', '0', '0.000', '0.0000', '0.0E+00'][i]
    ws.cell(r + 3, 2 + j).fill = YEL; ws.cell(r + 3, 2 + j).font = fBlue; ws.cell(r + 2, 2 + j).fill = RES
    b.check("'Equilibrium'!%s%d" % (c, r + 2), K); b.check("'Equilibrium'!%s%d" % (c, r + 4), 0, 1)
s2.note('per 100 mol/s of feed: n_SO2 = 7.8(1 − X), n_SO3 = 7.8 X, n_O2 = 10.8 − 3.9 X, n_tot = 100 − 3.9 X', row=r + 6)
s2.widths({'B': 15, 'C': 15})
b.save()
print('chapter 2 done')
