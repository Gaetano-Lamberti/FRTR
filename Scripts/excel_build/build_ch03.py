"""Excel workbooks of Chapter 3 (examples 3.1-3.8, problems 3.1-3.10; 3.3, 3.4, 3.6 are derivations)."""
from xl_common import *
import numpy as np

CH = 'ch03'
R = 8.314

# ---------------- Example 3.1
b = Book(CH, 'ex_3_1', 'Example 3.1 - Units of the rate constant', '2 NO2 -> 2 NO + O2 at 600 K, −r_NO2 = kp p_NO2², kp = 4.0e-5 mol/(m3 s kPa²)')
s = b.sheet('Solution', 'Example 3.1 - From kp to kC', 'pi = Ci RT: kC = kp (RT)²; r = −r_NO2/2.')
s.rows([('kp', 4.0e-5, 'mol/(m3 s kPa²)', '', 'kp', 'in'), ('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('T', 600, 'K', '', 'T_', 'in'), ('p NO2', 50, 'kPa', '', 'pNO2', 'in'),
        ('kp in Pa', '=kp*1E-6', 'mol/(m3 s Pa²)', '', 'kpPa', 'calc', '0.000E+00'), ('RT', '=R_gas*T_', 'J/mol', '', 'RT', 'calc', '0'),
        ('kC for NO2', '=kpPa*RT^2', 'm3/(mol s)', '−r_NO2 = kC C²', 'kC', 'res', '0.000E+00'), ('k for r', '=kC/2', 'm3/(mol s)', 'r = −r_NO2/2 = k C²', 'k_', 'res', '0.000E+00'),
        ('C NO2', '=pNO2*1000/RT', 'mol/m3', '', 'C_', 'calc', '0.00'), ('r = k C²', '=k_*C_^2', 'mol/(m3 s)', '', 'r_', 'res', '0.000'),
        ('−r NO2', '=2*r_', 'mol/(m3 s)', '', 'rNO2', 'res', '0.000'), ('check: kp p²', '=kp*pNO2^2', 'mol/(m3 s)', 'same value', None, 'calc', '0.000')], fmt='0.0000')
b.check('rNO2', 4e-5 * 2500); b.check('kC', 4e-11 * (R * 600)**2); b.save()

# ---------------- Example 3.2
b = Book(CH, 'ex_3_2', 'Example 3.2 - Reversible reaction H2 + I2 = 2 HI', '700 K, kf = 0.05 L/(mol s), KC = 54, CA0 = CB0 = 10 mol/m3')
s = b.sheet('Solution', 'Example 3.2', 'r = kf (CA CB − C_HI²/KC); at equilibrium KC = 4 Xe²/(1 − Xe)².')
s.rows([('kf', 0.05, 'L/(mol s)', '', 'kf', 'in'), ('KC', 54, '-', '', 'KC', 'in'), ('CA0 = CB0', 10, 'mol/m3', '', 'C0', 'in'),
        ('kb = kf/KC', '=kf/KC', 'L/(mol s)', '', 'kb', 'res', '0.000E+00'), ('initial rate', '=kf*1E-3*C0^2', 'mol/(m3 s)', 'no HI', 'r0', 'res', '0.000E+00'),
        ('√KC', '=SQRT(KC)', '-', '', None, 'calc', '0.00'), ('Xe = √KC/(2 + √KC)', '=SQRT(KC)/(2+SQRT(KC))', '-', '', 'Xe', 'res', '0.000')], fmt='0.0000')
b.check('Xe', np.sqrt(54) / (2 + np.sqrt(54))); b.check('kb', 0.05 / 54); b.save()

b = Book(CH, 'ex_3_3', 'Example 3.3 - Pseudo-first order in excess water', 'Hydrolysis with water at 50 mol/L: the change of C_water is at most 0.5 mol/L')
s = b.sheet('Solution', 'Example 3.3', '')
s.rows([('C water', 50, 'mol/L', '', 'CW', 'in'), ('max change of C water', 0.5, 'mol/L', 'all the ester reacted', 'dCW', 'in'), ('k′ (pseudo-first order)', 2.5e-3, '1/s', 'measured', 'kp', 'in'),
        ('max error of the pseudo-first-order law', '=dCW/CW', '-', '', 'err', 'res', '0.0%'), ('k = k′/C water', '=kp/CW', 'L/(mol s)', '', 'k_', 'res', '0.0E+00'),
        ('k', '=k_*1E-3', 'm3/(mol s)', '', None, 'res', '0.0E+00')])
b.check('err', 0.01); b.check('k_', 5e-5); b.save()

# ---------------- Example 3.4: H2 + Br2, pseudo-steady state
b = Book(CH, 'ex_3_4', 'Example 3.4 - H2 + Br2: rate law from the mechanism', 'Pseudo-steady state of Br and H, checked with arbitrary values of the constants')
s = b.sheet('Solution', 'Example 3.4 - PSSH', 'Sum of the two PSSH equations: 2 r1 = 2 r−1, so C_Br = √(k1 C_Br2/k−1); then C_H from r2 = r3 + r−2.')
k1, km1, k2, k3, km2 = 1.2, 0.8, 3.0, 2.5, 1.7; H2, Br2, HBr = 1.0, 0.6, 0.4
s.rows([('k1', k1, '', 'Br2 -> 2 Br', 'k1', 'in'), ('k−1', km1, '', '2 Br -> Br2', 'km1', 'in'), ('k2', k2, '', 'Br + H2 -> HBr + H', 'k2', 'in'),
        ('k3', k3, '', 'H + Br2 -> HBr + Br', 'k3', 'in'), ('k−2', km2, '', 'H + HBr -> H2 + Br', 'km2', 'in'),
        ('C H2', H2, '', '', 'CH2', 'in'), ('C Br2', Br2, '', '', 'CBr2', 'in'), ('C HBr', HBr, '', '', 'CHBr', 'in'),
        ('C Br (PSSH)', '=SQRT(k1*CBr2/km1)', '', '', 'CBr', 'calc'), ('C H (PSSH)', '=k2*CBr*CH2/(k3*CBr2+km2*CHBr)', '', '', 'CH_', 'calc'),
        ('balance of Br', '=2*k1*CBr2-2*km1*CBr^2-k2*CBr*CH2+k3*CH_*CBr2+km2*CH_*CHBr', '', 'must be 0', 'bBr', 'calc', '0.0E+00'),
        ('balance of H', '=k2*CBr*CH2-k3*CH_*CBr2-km2*CH_*CHBr', '', 'must be 0', 'bH', 'calc', '0.0E+00'),
        ('r (mechanism) = k3 C_H C_Br2', '=k3*CH_*CBr2', '', '', 'r_mech', 'res', '0.000000'),
        ('r (rate law)', '=k2*SQRT(k1/km1)*CH2*SQRT(CBr2)/(1+km2/k3*CHBr/CBr2)', '', 'same value', 'r_law', 'res', '0.000000')], fmt='0.0000')
Br = np.sqrt(k1 * Br2 / km1); Hh = k2 * Br * H2 / (k3 * Br2 + km2 * HBr)
b.check('r_mech', k3 * Hh * Br2); b.check('r_law', k3 * Hh * Br2); b.check('bH', 0); b.check('bBr', 0); b.save()

# ---------------- Example 3.5 Michaelis-Menten, Example 3.6 Lindemann
b = Book(CH, 'ex_3_5', 'Example 3.5 - Michaelis-Menten kinetics', 'E + S = ES -> E + P, pseudo-steady state of ES')
s = b.sheet('Solution', 'Example 3.5', 'C_ES from k1 (E0 − C_ES) C_S = (k−1 + k2) C_ES; r = k2 C_ES = rmax C_S/(KM + C_S).')
s.rows([('k1', 2.0, '', '', 'k1', 'in'), ('k−1', 1.0, '', '', 'km1', 'in'), ('k2', 0.5, '', '', 'k2', 'in'), ('E0', 0.01, '', '', 'E0', 'in'),
        ('KM = (k−1 + k2)/k1', '=(km1+k2)/k1', '', '', 'KM', 'res'), ('rmax = k2 E0', '=k2*E0', '', '', 'rmax', 'res')], fmt='0.0000')
r0, r1 = s.table(['C_S', 'C_ES', 'r = k2 C_ES', 'rmax C_S/(KM + C_S)'], 3, [lambda i, r: [0.5, 2.0, 10.0][i], lambda i, r: '=k1*E0*A%d/(k1*A%d+km1+k2)' % (r, r),
                 lambda i, r: '=k2*B%d' % r, lambda i, r: '=rmax*A%d/(KM+A%d)' % (r, r)], fmt='0.000000')
for r in range(r0, r1 + 1): s.ws.cell(r, 1).font = fBlue
for i, S in enumerate((0.5, 2, 10)):
    b.check("'Solution'!D%d" % (r0 + i), 0.5 * 0.01 * S / (0.75 + S))
b.save()

b = Book(CH, 'ex_3_6', 'Example 3.6 - Lindemann mechanism', 'Unimolecular reaction: k_uni = k1 k2 C_M/(k−1 C_M + k2)')
s = b.sheet('Solution', 'Example 3.6', 'High pressure: k_uni -> k∞ = k1 k2/k−1 (first order); low pressure: k_uni -> k1 C_M (second order).')
s.rows([('k1', 1.0, '', '', 'k1', 'in'), ('k−1', 10.0, '', '', 'km1', 'in'), ('k2', 1.0, '', '', 'k2', 'in'), ('k∞ = k1 k2/k−1', '=k1*k2/km1', '', '', 'kinf', 'res')], fmt='0.0000')
r0, r1 = s.table(['C_M', 'k_uni', 'k_uni/k∞', 'k1 C_M'], 9, [lambda i, r: 10.0**(i - 4), lambda i, r: '=k1*k2*A%d/(km1*A%d+k2)' % (r, r),
                 lambda i, r: '=B%d/kinf' % r, lambda i, r: '=k1*A%d' % r], fmt='0.000E+00')
s.chart(1, [2, 4], r0, r1, 'F4', 'Lindemann: k_uni versus C_M', 'C_M', 'k', names=['k_uni', 'k1 C_M'], log='x')
for i in range(9):
    CM = 10.0**(i - 4); b.check("'Solution'!B%d" % (r0 + i), CM / (10 * CM + 1))
b.save()

# ---------------- Example 3.7, Problem 3.8: activation energy from two rate constants
b = Book(CH, 'ex_3_7', 'Example 3.7 - Activation energy from pasteurization times', '30 min at 63 °C or 15 s at 74 °C give the same effect')
s = b.sheet('Solution', 'Example 3.7', 'Same conversion: k2/k1 = t1/t2; Ea = R ln(k2/k1)/(1/T1 − 1/T2).')
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('T1', 336.15, 'K', '63 °C', 'T1', 'in'), ('t1', 30, 'min', '', 'time1', 'in'),
        ('T2', 347.15, 'K', '74 °C', 'T2', 'in'), ('t2', 15, 's', '', 'time2', 'in'), ('k2/k1 = t1/t2', '=time1*60/time2', '-', '', 'ratio', 'calc', '0'),
        ('Ea', '=R_gas*LN(ratio)/(1/T1-1/T2)', 'J/mol', '', 'Ea', 'res', '0')], fmt='0.000')
b.check('Ea', R * np.log(120) / (1 / 336.15 - 1 / 347.15)); b.save()

b = Book(CH, 'pr_3_8', 'Problem 3.8 - Arrhenius parameters from two temperatures', 'k = 1e-4 1/s at 300 K and 3e-3 1/s at 330 K; k at 350 K')
s = b.sheet('Solution', 'Problem 3.8', '')
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('T1', 300, 'K', '', 'T1', 'in'), ('k1', 1e-4, '1/s', '', 'k1_', 'in'), ('T2', 330, 'K', '', 'T2', 'in'),
        ('k2', 3e-3, '1/s', '', 'k2_', 'in'), ('T', 350, 'K', '', 'T_', 'in'),
        ('Ea', '=R_gas*LN(k2_/k1_)/(1/T1-1/T2)', 'J/mol', '', 'Ea', 'res', '0'), ('k0', '=k1_*EXP(Ea/(R_gas*T1))', '1/s', '', 'k0', 'res', '0.00E+00'),
        ('k(T)', '=k0*EXP(-Ea/(R_gas*T_))', '1/s', '', 'kT', 'res', '0.00E+00')], fmt='0.000')
Ea = R * np.log(30) / (1 / 300 - 1 / 330); b.check('Ea', Ea); b.check('kT', 1e-4 * np.exp(Ea / R * (1 / 300 - 1 / 350))); b.save()

# ---------------- Example 3.8, Problems 3.9, 3.10: kinetics and equilibrium
b = Book(CH, 'ex_3_8', 'Example 3.8 - Rate constant of the reverse reaction', 'H2 + I2 = 2 HI: kb from kf and the thermodynamics, KC = kf/kb')
s = b.sheet('Solution', 'Example 3.8', 'Eb = Ef − ΔH°; k0b = k0f exp(−ΔS°/R) (Δν = 0).')
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('ΔHf° HI', 26.48e3, 'J/mol', '', 'H_HI', 'in'), ('ΔHf° I2(g)', 62.44e3, 'J/mol', '', 'H_I2', 'in'),
        ('S° HI', 206.59, 'J/(mol K)', '', 'S_HI', 'in'), ('S° H2', 130.68, 'J/(mol K)', '', 'S_H2', 'in'), ('S° I2(g)', 260.69, 'J/(mol K)', '', 'S_I2', 'in'),
        ('k0f', 1e11, 'L/(mol s)', '', 'k0f', 'in'), ('Ef', 165e3, 'J/mol', '', 'Ef', 'in'), ('T', 700, 'K', '', 'T_', 'in'),
        ('ΔH°', '=2*H_HI-H_I2', 'J/mol', '', 'dH', 'res', '0'), ('ΔS°', '=2*S_HI-S_H2-S_I2', 'J/(mol K)', '', 'dS', 'res', '0.00'),
        ('Eb = Ef − ΔH°', '=Ef-dH', 'J/mol', '', 'Eb', 'res', '0'), ('k0b = k0f exp(−ΔS°/R)', '=k0f*EXP(-dS/R_gas)', 'L/(mol s)', '', 'k0b', 'res', '0.00E+00'),
        ('kf(T)', '=k0f*EXP(-Ef/(R_gas*T_))', 'L/(mol s)', '', 'kf', 'res', '0.0000'), ('kb(T)', '=k0b*EXP(-Eb/(R_gas*T_))', 'L/(mol s)', '', 'kb', 'res', '0.000E+00'),
        ('KC = kf/kb', '=kf/kb', '-', 'measured: 54', 'KC', 'res', '0.0')], fmt='0.000')
dH = 2 * 26.48e3 - 62.44e3; dS = 2 * 206.59 - 130.68 - 260.69
b.check('KC', np.exp(-dH / (R * 700) + dS / R)); b.check('Eb', 165e3 - dH); b.save()

b = Book(CH, 'pr_3_9', 'Problem 3.9 - Equilibrium constant from kinetics and from thermodynamics', 'H2 + I2 = 2 HI: ln KC from the Arrhenius parameters (constant ΔH°, ΔS°) and from Eq. (1.15) with constant ΔCp (Figure A4.1)')
s = b.sheet('Solution', 'Problem 3.9', '')
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('ΔH° (298 K)', -9480, 'J/mol', '', 'dH0', 'in'), ('ΔS° (298 K)', 21.81, 'J/(mol K)', '', 'dS0', 'in'),
        ('cp H2', 28.84, 'J/(mol K)', '', 'cpH2', 'in'), ('cp I2', 36.90, 'J/(mol K)', '', 'cpI2', 'in'), ('cp HI', 29.16, 'J/(mol K)', '', 'cpHI', 'in'),
        ('T0', 298.15, 'K', '', 'T0', 'in'), ('ΔCp', '=2*cpHI-cpH2-cpI2', 'J/(mol K)', '', 'dCp', 'res', '0.00')], fmt='0.000')
r0, r1 = s.table(['T (K)', '1000/T', 'ln KC (kinetics)', 'ln KC (Eq. 1.15)', 'KC (kinetics)', 'KC (Eq. 1.15)'], 11, [
    lambda i, r: 300 + 50 * i, lambda i, r: '=1000/A%d' % r, lambda i, r: '=-dH0/(R_gas*A%d)+dS0/R_gas' % r,
    lambda i, r: '=-((dH0+dCp*(A{0}-T0))-A{0}*(dS0+dCp*LN(A{0}/T0)))/(R_gas*A{0})'.format(r), lambda i, r: '=EXP(C%d)' % r, lambda i, r: '=EXP(D%d)' % r],
    fmt=['0', '0.000', '0.000', '0.000', '0.0', '0.0'])
s.chart(2, [3, 4], r0, r1, 'H4', 'Figure A4.1: ln KC', '1000/T (1/K)', 'ln KC', names=['kinetic parameters', 'Eq. (1.15)'])
dCp = 2 * 29.16 - 28.84 - 36.90
for i, T in enumerate(range(300, 801, 50)):
    if T in (300, 700, 800):
        b.check("'Solution'!D%d" % (r0 + i), -((-9480 + dCp * (T - 298.15)) - T * (21.81 + dCp * np.log(T / 298.15))) / (R * T))
b.save()

b = Book(CH, 'pr_3_10', 'Problem 3.10 - Forward and reverse Arrhenius parameters', 'ΔH° = 80 kJ/mol, Ef = 120 kJ/mol, ΔS° = 30 J/(mol K)')
s = b.sheet('Solution', 'Problem 3.10', '')
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('ΔH°', 80e3, 'J/mol', '', 'dH', 'in'), ('Ef', 120e3, 'J/mol', '', 'Ef', 'in'), ('ΔS°', 30, 'J/(mol K)', '', 'dS', 'in'),
        ('Eb = Ef − ΔH°', '=Ef-dH', 'J/mol', '', 'Eb', 'res', '0'), ('k0f/k0b = exp(ΔS°/R)', '=EXP(dS/R_gas)', '-', '', 'r0', 'res', '0.0'),
        ('T at which kf = kb', '=dH/dS', 'K', 'KC = 1', 'Teq', 'res', '0')], fmt='0.000')
b.check('Eb', 40e3); b.check('r0', np.exp(30 / R)); b.check('Teq', 80e3 / 30); b.save()

# ---------------- Problems 3.1, 3.2, 3.5, 3.7
b = Book(CH, 'pr_3_1', 'Problem 3.1 - Units of the rate constant', 'A + 2 B -> C, −rA = 0.2 CA CB with k in L/(mol min)')
s = b.sheet('Solution', 'Problem 3.1', '')
s.rows([('k', 0.2, 'L/(mol min)', '', 'k_', 'in'), ('k in SI', '=k_*1E-3/60', 'm3/(mol s)', 'r = −rA', 'kSI', 'res', '0.000E+00'),
        ('coefficient of −rB', '=2*kSI', 'm3/(mol s)', '−rB = 2 r', None, 'res', '0.000E+00')])
b.check('kSI', 0.2e-3 / 60); b.save()

b = Book(CH, 'pr_3_2', 'Problem 3.2 - kp and kC for order 3/2', 'kp = 2.5e-3 mol m-3 s-1 bar^-1.5 at 500 K')
s = b.sheet('Solution', 'Problem 3.2', 'p = C RT: kC = kp (RT/1e5)^1.5 with p in bar.')
s.rows([('kp', 2.5e-3, 'mol/(m3 s bar^1.5)', '', 'kp', 'in'), ('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('T', 500, 'K', '', 'T_', 'in'),
        ('kC', '=kp*(R_gas*T_/1E5)^1.5', '(mol/m3)^-0.5 /s', '', 'kC', 'res', '0.000E+00')])
b.check('kC', 2.5e-3 * (R * 500 / 1e5)**1.5); b.save()

b = Book(CH, 'pr_3_5', 'Problem 3.5 - Apparent order of the Michaelis-Menten law', 'n = d ln r/d ln C_S = KM/(KM + C_S)')
s = b.sheet('Solution', 'Problem 3.5', 'C_S/KM = 1/n − 1.')
r0, r1 = s.table(['apparent order n', 'C_S/KM'], 3, [lambda i, r: [0.9, 0.5, 0.1][i], lambda i, r: '=1/A%d-1' % r], fmt='0.000')
for r in range(r0, r1 + 1): s.ws.cell(r, 1).font = fBlue
s.note('first-order law within 10% (n ≥ 0.9) for C_S ≤ 0.111 KM; zero order within 10% for C_S ≥ 9 KM')
b.check("'Solution'!B%d" % r0, 1 / 0.9 - 1); b.check("'Solution'!B%d" % r1, 9); b.save()

b = Book(CH, 'pr_3_7', 'Problem 3.7 - Decomposition of N2O5 (Ogg mechanism)', 'Pseudo-steady state of NO3 and NO, checked with arbitrary values of the constants')
s = b.sheet('Solution', 'Problem 3.7', 'r2 = r3 gives C_NO = k2 C_NO2/k3; then k1 C = C_NO3 (k−1 + 2 k2) C_NO2.')
s.rows([('k1', 0.8, '', 'N2O5 -> NO2 + NO3', 'k1', 'in'), ('k−1', 2.0, '', 'NO2 + NO3 -> N2O5', 'km1', 'in'), ('k2', 0.3, '', 'NO2 + NO3 -> NO2 + O2 + NO', 'k2', 'in'),
        ('k3', 5.0, '', 'NO + NO3 -> 2 NO2', 'k3', 'in'), ('C N2O5', 1.3, '', '', 'C_', 'in'), ('C NO2', 0.7, '', 'arbitrary', 'CNO2', 'in'),
        ('C NO3 (PSSH)', '=k1*C_/((km1+2*k2)*CNO2)', '', '', 'CNO3', 'calc'), ('C NO (PSSH)', '=k2*CNO2/k3', '', '', 'CNO', 'calc'),
        ('−R N2O5 (mechanism)', '=k1*C_-km1*CNO3*CNO2', '', '', 'r_mech', 'res', '0.000000'),
        ('2 k1 k2 C/(k−1 + 2 k2)', '=2*k1*k2*C_/(km1+2*k2)', '', 'rate law: same value', 'r_law', 'res', '0.000000')], fmt='0.0000')
b.check('r_law', 2 * 0.8 * 0.3 * 1.3 / (2 + 0.6)); b.check('r_mech', 2 * 0.8 * 0.3 * 1.3 / (2 + 0.6)); b.save()
print('chapter 3 done')
