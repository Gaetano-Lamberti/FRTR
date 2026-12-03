"""Excel workbooks of Chapter 7 (examples 7.1-7.6, problems 7.1-7.9; 7.10 is a discussion)."""
from ch04_tools import *
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar, minimize, fsolve

CH = 'ch07'
R = 8.314
kf1 = lambda T, kr=0.010, Tr=300, E=70e3: kr * np.exp(-E / R * (1 / T - 1 / Tr))
KDEF = [('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('k at Tref', 0.010, '1/min', '', 'kref', 'in'), ('Tref', 300, 'K', '', 'Tref', 'in'), ('Ea', 70e3, 'J/mol', '', 'Ea', 'in')]
KT = lambda T: 'kref*EXP(-Ea/R_gas*(1/(%s)-1/Tref))' % T


def adiabat(s, T0, dTad, Xf, N, name):
    """table X, T, 1/(k(T)(1 − X)), cumulative trapezoid; returns (r0, r1)"""
    r0, r1 = s.table(['XA', 'T (K)', 'CA0/(−rA) (min)', '∫ (min)'], N + 1, [
        lambda i, r: '=%s*%d/%d' % (Xf, i, N), lambda i, r: '=%s+%s*A%d' % (T0, dTad, r), lambda i, r: '=1/(%s*(1-A%d))' % (KT('B%d' % r), r),
        lambda i, r: 0 if i == 0 else '=D%d+(A%d-A%d)*(C%d+C%d)/2' % (r - 1, r, r - 1, r, r - 1)], fmt='0.0000')
    s.mark(r1, 4, name=name)
    return r0, r1


# ---------------- Example 7.1, Problems 7.1, 7.2: adiabatic batch / PFR / CSTR
b = Book(CH, 'ex_7_1', 'Example 7.1 - Adiabatic operation of an exothermic reaction', 'A -> R, first order, k = 0.010 1/min at 300 K, Ea = 70 kJ/mol, ΔHr = −150 kJ/mol, CA0 = 2 mol/L, ρcp = 4 kJ/(L K)',
         [('Solution', 'T = T0 + ΔTad X along the adiabat; t (batch) = τ (PFR) = ∫ dX/(k(T)(1 − X)) by the trapezoidal rule (step 0.005)')])
s = b.sheet('Solution', 'Example 7.1', 'CSTR: τ = X/(k(T)(1 − X)) at the outlet; best combination: CSTR up to the minimum of 1/(−rA), then PFR.')
pos = s.rows(KDEF + [('ΔHr', -150, 'kJ/mol', '', 'dH', 'in'), ('CA0', 2.0, 'mol/L', '', 'CA0', 'in'), ('ρ cp', 4.0, 'kJ/(L K)', '', 'rcp', 'in'),
                     ('T0', 300, 'K', '', 'T0', 'in'), ('XA', 0.9, '-', '', 'Xf', 'in'), ('ΔTad', '=-dH*CA0/rcp', 'K', 'Eq. (7.4)', 'dTad', 'res'),
                     ('T at XA', '=T0+dTad*Xf', 'K', '', 'Tf', 'res'), ('t isothermal batch at T0', '=LN(1/(1-Xf))/%s' % KT('T0'), 'min', '', 'tiso', 'res', '0.0'),
                     ('t adiabatic batch = τ PFR', '=tad', 'min', 'trapezoidal rule', None, 'res', '0.00'),
                     ('τ adiabatic CSTR', '=Xf/(%s*(1-Xf))' % KT('Tf'), 'min', '', 'tC', 'res', '0.00'),
                     ('X at the minimum of 1/(−rA)', 0, '-', 'from the table', 'Xm', 'res'), ('τ CSTR to Xm', 0, 'min', '', 't1', 'calc', '0.00'),
                     ('τ PFR from Xm', '=tad-t2a', 'min', '', 't2', 'calc', '0.00'), ('τ CSTR + PFR', '=t1+t2', 'min', '', 'tCP', 'res', '0.00')], fmt='0.0000')
r0, r1 = adiabat(s, 'T0', 'dTad', 'Xf', 180, 'tad')
s.ws.cell(pos['Xm'], 2).value = '=INDEX(A%d:A%d,MATCH(MIN(C%d:C%d),C%d:C%d,0))' % (r0, r1, r0, r1, r0, r1)
s.ws.cell(pos['t1'], 2).value = '=Xm*MIN(C%d:C%d)' % (r0, r1)
s.rows([('∫ up to Xm', '=INDEX(D%d:D%d,MATCH(MIN(C%d:C%d),C%d:C%d,0))' % (r0, r1, r0, r1, r0, r1), 'min', '', 't2a', 'calc')], head=False)
s.chart(1, [3], r0, r1, 'G4', 'Levenspiel plot along the adiabat', 'XA', 'CA0/(−rA) (min)', log='y', w=12, h=7)
f = lambda X: 1 / (kf1(300 + 75 * X) * (1 - X))
b.check('tad', quad(f, 0, 0.9)[0], 2e-3); b.check('tC', 0.9 * f(0.9)); b.check('tiso', np.log(10) / 0.01); b.check('tCP', 4.2, 2e-2); b.save()

b = Book(CH, 'pr_7_1', 'Problem 7.1 - Example 7.1 with a diluted feed', 'CA0 = 1.0 mol/L: ΔTad halved')
s = b.sheet('Solution', 'Problem 7.1', '')
s.rows(KDEF + [('ΔHr', -150, 'kJ/mol', '', 'dH', 'in'), ('CA0', 1.0, 'mol/L', '', 'CA0', 'in'), ('ρ cp', 4.0, 'kJ/(L K)', '', 'rcp', 'in'),
               ('T0', 300, 'K', '', 'T0', 'in'), ('XA', 0.9, '-', '', 'Xf', 'in'), ('ΔTad', '=-dH*CA0/rcp', 'K', '', 'dTad', 'res'), ('T final', '=T0+dTad*Xf', 'K', '', 'Tf', 'res'),
               ('t adiabatic batch', '=tad', 'min', '', None, 'res', '0.00'), ('t isothermal', '=LN(1/(1-Xf))/kref', 'min', '', None, 'calc', '0.0')], fmt='0.0000')
adiabat(s, 'T0', 'dTad', 'Xf', 180, 'tad')
b.check('tad', 45.867096, 2e-3); b.save()

b = Book(CH, 'pr_7_2', 'Problem 7.2 - Adiabatic operation of an endothermic reaction', 'Illustration: first order, k = 0.10 1/min at 350 K, Ea = 70 kJ/mol, T0 = 350 K, ΔTad = −40 K (Figure A4.16)')
s = b.sheet('Solution', 'Problem 7.2', 'The temperature falls along the reactor: 1/(−rA) grows much faster than in the isothermal reactor.')
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('k at Tref', 0.10, '1/min', '', 'kref', 'in'), ('Tref', 350, 'K', '', 'Tref', 'in'), ('Ea', 70e3, 'J/mol', '', 'Ea', 'in'),
        ('T0', 350, 'K', '', 'T0', 'in'), ('ΔTad', -40, 'K', '', 'dTad', 'in'), ('XA', 0.9, '-', '', 'Xf', 'in'),
        ('t adiabatic', '=tad', 'min', '', None, 'res', '0.0'), ('t isothermal at T0', '=LN(1/(1-Xf))/kref', 'min', '', None, 'res', '0.00'),
        ('k(314 K)/k(350 K)', '=EXP(-Ea/R_gas*(1/314-1/350))', '-', '', 'kr', 'res')], fmt='0.0000')
r0, r1 = adiabat(s, 'T0', 'dTad', 'Xf', 180, 'tad')
s.chart(1, [3], r0, r1, 'G4', 'Levenspiel plot along the adiabat', 'XA', 'CA0/(−rA) (min)', w=12, h=7)
b.check('tad', 181.952637, 3e-3); b.check('kr', 0.063419056); b.save()

# ---------------- Example 7.2: reversible exothermic reaction
kfT = lambda T: 0.050 * np.exp(-50e3 / R * (1 / T - 1 / 300)); KT2 = lambda T: 100 * np.exp(60e3 / R * (1 / T - 1 / 300))
r72 = lambda X, T: kfT(T) * (1 - X) - kfT(T) / KT2(T) * X
Xe72 = lambda T: KT2(T) / (1 + KT2(T))
tiso = lambda T: -np.log(1 - 0.8 / Xe72(T)) / (kfT(T) * (1 + 1 / KT2(T)))
oi = minimize_scalar(tiso, bounds=(300, 346), method='bounded')


def tau_stages(p, N):
    Tin, Xs = p[:N], np.r_[0, p[N:], 0.8]; tot = 0.0
    for j in range(N):
        a_, b_ = Xs[j], Xs[j + 1]; Tj = lambda X: Tin[j] + 60 * (X - a_)
        if b_ <= a_ or Tj(b_) > 370 or r72(b_, Tj(b_)) <= 0: return 1e3
        tot += quad(lambda X: 1 / r72(X, Tj(X)), a_, b_)[0]
    return tot


st = {N: minimize(tau_stages, p0, args=(N,), method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-9, maxiter=8000))
      for N, p0 in [(2, [333, 326, 0.54]), (3, [343, 339, 332, 0.44, 0.67])]}
b = Book(CH, 'ex_7_2', 'Example 7.2 - Reversible exothermic reaction A = R', 'kf = 0.050 1/min at 300 K (Ef = 50 kJ/mol), KC = 100 at 300 K (ΔHr = −60 kJ/mol), XA = 0.80, T ≤ 370 K',
         [('Data', 'rate r/CA0 = kf (1 − X) − kb X, equilibrium'), ('Isothermal', 'best isothermal PFR: Solver minimizes τ changing T (yellow)'),
          ('Optimal', 'optimal temperature progression: T_opt(X) from dr/dT = 0 (Eq. 7.5), limited to 370 K; τ by the trapezoidal rule'),
          ('2 stages, 3 stages', 'adiabatic beds (ΔTad = 60 K) with interstage cooling: Solver minimizes the total τ changing the inlet temperatures and the intermediate conversions')])
s = b.sheet('Data', 'Example 7.2 - data', '')
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('kf at 300 K', 0.05, '1/min', '', 'kf0', 'in'), ('Ef', 50e3, 'J/mol', '', 'Ef', 'in'),
        ('KC at 300 K', 100, '-', '', 'K0', 'in'), ('ΔHr', -60e3, 'J/mol', '', 'dHr', 'in'), ('Eb = Ef − ΔHr', '=Ef-dHr', 'J/mol', '', 'Eb', 'calc'),
        ('XA', 0.8, '-', '', 'Xf', 'in'), ('Tmax', 370, 'K', '', 'Tmax', 'in'), ('ΔTad', 60, 'K', 'adiabatic stages', 'dTad', 'in'),
        ('k0f', '=kf0*EXP(Ef/(R_gas*300))', '1/min', '', 'k0f', 'calc', '0.000E+00'), ('k0b', '=kf0/K0*EXP(Eb/(R_gas*300))', '1/min', '', 'k0b', 'calc', '0.000E+00')], fmt='0.0000')
s.section('Equilibrium conversion')
r0, r1 = s.table(['T (K)', 'KC', 'XAe'], 9, [lambda i, r: 290 + 10 * i, lambda i, r: '=K0*EXP(-dHr/R_gas*(1/A%d-1/300))' % r, lambda i, r: '=B%d/(1+B%d)' % (r, r)], fmt='0.000')
b.check("'Data'!C%d" % (r0 + 6), Xe72(350))
KF = lambda T: 'kf0*EXP(-Ef/R_gas*(1/(%s)-1/300))' % T
KB = lambda T: '%s/(K0*EXP(-dHr/R_gas*(1/(%s)-1/300)))' % (KF(T), T)
RATE = lambda X, T: '(%s*(1-(%s))-%s*(%s))' % (KF(T), X, KB(T), X)
s = b.sheet('Isothermal', 'Best isothermal PFR', 'τ = −ln(1 − X/XAe)/(kf + kb).')
pos = s.rows([('T', round(oi.x, 8), 'K', 'Solver variable', 'Tiso', 'goal'), ('kf', '=' + KF('Tiso'), '1/min', '', 'kfi', 'calc'), ('kb', '=' + KB('Tiso'), '1/min', '', 'kbi', 'calc'),
              ('XAe', '=kfi/(kfi+kbi)', '-', '', 'Xei', 'calc'), ('τ', '=-LN(1-Xf/Xei)/(kfi+kbi)', 'min', 'Solver objective (minimize)', 'tauI', 'res')], fmt='0.0000')
b.solver_model(s.ws, s.ref(pos['tauI']), s.ref(pos['Tiso']), cons=[(s.ref(pos['Tiso']), 1, 346)])
b.check('tauI', oi.fun)
s = b.sheet('Optimal', 'Optimal temperature progression', 'T_opt = (Eb − Ef)/(R ln(Eb k0b X/(Ef k0f (1 − X)))), at most Tmax.')
N = 160
r0, r1 = s.table(['XA', 'T opt (K)', 'r/CA0 (1/min)', '1/(r/CA0)', 'τ (min)'], N + 1, [
    lambda i, r: '=Xf*%d/%d' % (i, N),
    lambda i, r: '=IF(Eb*k0b*A{0}/(Ef*k0f*(1-A{0}))<=1,Tmax,MIN(Tmax,(Eb-Ef)/(R_gas*LN(Eb*k0b*A{0}/(Ef*k0f*(1-A{0}))))))'.format(r),
    lambda i, r: '=' + RATE('A%d' % r, 'B%d' % r), lambda i, r: '=1/C%d' % r,
    lambda i, r: 0 if i == 0 else '=E%d+(A%d-A%d)*(D%d+D%d)/2' % (r - 1, r, r - 1, r, r - 1)], fmt='0.0000')
s.mark(r1, 5, name='tauOpt')
s.chart(1, [2], r0, r1, 'G4', 'Optimal temperature progression', 'XA', 'T (K)', w=12, h=7)
Topt = lambda X: minimize_scalar(lambda T: -r72(X, T), bounds=(280, 370), method='bounded').x
b.check('tauOpt', quad(lambda X: 1 / r72(X, Topt(X)), 0, 0.8, limit=200)[0], 3e-3)
for Nst in (2, 3):
    o = st[Nst]; tg = 's%d' % Nst
    s = b.sheet('%d stages' % Nst, '%d adiabatic stages with interstage cooling' % Nst, 'Solver: minimize the total τ (pink) changing the yellow cells; constraints: T out ≤ Tmax, X increasing.')
    rows = [('T in, stage %d' % (j + 1), round(o.x[j], 6), 'K', 'Solver variable', 'Tin%d_%s' % (j + 1, tg), 'goal') for j in range(Nst)]
    rows += [('X out, stage %d' % (j + 1), round(o.x[Nst + j], 8), '-', 'Solver variable', 'Xo%d_%s' % (j + 1, tg), 'goal') for j in range(Nst - 1)]
    rows += [('total τ', 0, 'min', 'Solver objective', 'tau_' + tg, 'res')]
    pos = s.rows(rows, fmt='0.0000')
    lims = ['0'] + ['Xo%d_%s' % (j + 1, tg) for j in range(Nst - 1)] + ['Xf']
    M = 60; cols = []; ends = []
    for j in range(Nst):
        c0 = 1 + 5 * j; Lx, LT, Lr, Li = [get_column_letter(c0 + q) for q in range(4)]
        s.ws.cell(s.r, c0, 'stage %d' % (j + 1)).font = fB
        s.r += 1
        a_, z_ = lims[j], lims[j + 1]; Tin = 'Tin%d_%s' % (j + 1, tg)
        rr0, rr1 = s.table(['X', 'T', '1/(r/CA0)', 'τ'], M + 1, [
            lambda i, r, a_=a_, z_=z_: '=%s+(%s-%s)*%d/%d' % (a_, z_, a_, i, M), lambda i, r, a_=a_, Tin=Tin, Lx=Lx: '=%s+dTad*(%s%d-%s)' % (Tin, Lx, r, a_),
            lambda i, r, Lx=Lx, LT=LT: '=1/' + RATE('%s%d' % (Lx, r), '%s%d' % (LT, r)),
            lambda i, r, Lx=Lx, Lr=Lr, Li=Li: 0 if i == 0 else '=%s%d+(%s%d-%s%d)*(%s%d+%s%d)/2' % (Li, r - 1, Lx, r, Lx, r - 1, Lr, r, Lr, r - 1)], col=c0, fmt='0.0000')
        ends.append('%s%d' % (Li, rr1)); cols.append((LT, rr1))
        s.r = rr0 - 2
    s.ws.cell(pos['tau_' + tg], 2).value = '=' + '+'.join(ends)
    sh = "'%d stages'!" % Nst
    cons = [(sh + '$%s$%d' % (LT, rr), 1, 370) for LT, rr in cols]
    b.solver_model(s.ws, sh + '$B$%d' % pos['tau_' + tg], sh + '$B$%d:$B$%d' % (pos['Tin1_' + tg], pos['tau_' + tg] - 1), cons=cons)
    b.check('tau_' + tg, o.fun, 2e-3)
b.save()

# ---------------- Example 7.3, Problem 7.5: adiabatic CSTR, multiplicity
G = lambda T, tau=10, dTad=75: dTad * kf1(T) * tau / (1 + kf1(T) * tau)


def ss(T0, tau=10, kap=0, Tc=300):
    F = lambda T: G(T, tau) - (T - T0) - kap * (T - Tc)
    Tg = np.linspace(min(T0, Tc) - 5, T0 + 80, 40001); v = F(Tg); i = np.where(np.diff(np.sign(v)))[0]
    return [brentq(F, Tg[j], Tg[j + 1]) for j in i]


def cstr_book(fname, title, sub, T0, tau, kap, notes, T0lines):
    b = Book(CH, fname, title, sub, [('Solution', notes)])
    s = b.sheet('Solution', title, 'G(T) = ΔTad k τ/(1 + k τ) (heat generation, Eq. 7.6); removal R(T) = (T − T0) + κ (T − Tc).')
    sts = ss(T0, tau, kap)
    rows = KDEF + [('ΔTad', 75, 'K', '', 'dTad', 'in'), ('τ', tau, 'min', '', 'tau', 'in'), ('T0', T0, 'K', '', 'T0', 'in'), ('κ', kap, '-', 'UA/(ρ cp V̇0)', 'kap', 'in'),
                   ('Tc', 300, 'K', '', 'Tc', 'in')]
    for j, T in enumerate(sts):
        rows += [('steady state %d: T' % (j + 1), round(T, 8), 'K', 'Goal Seek variable', 'Tss%d' % (j + 1), 'goal'),
                 ('residual G − R', '=dTad*{k}*tau/(1+{k}*tau)-(Tss{j}-T0)-kap*(Tss{j}-Tc)'.format(k=KT('Tss%d' % (j + 1)), j=j + 1), 'K', 'must be 0', 'e%d' % (j + 1), 'calc', '0.0E+00'),
                 ('XA', '={k}*tau/(1+{k}*tau)'.format(k=KT('Tss%d' % (j + 1))), '-', '', 'Xss%d' % (j + 1), 'res')]
        b.check('Tss%d' % (j + 1), T); b.check('e%d' % (j + 1), 0)
    s.rows(rows, fmt='0.0000')
    labs = ['T (K)', 'G(T)'] + ['R(T), T0 = %g' % t for t in T0lines]
    r0, r1 = s.table(labs, 221, [lambda i, r: 270 + 0.5 * i, lambda i, r: '=dTad*{k}*tau/(1+{k}*tau)'.format(k=KT('A%d' % r))] +
                     [(lambda i, r, t=t: '=(A%d-%g)+kap*(A%d-Tc)' % (r, t, r)) for t in T0lines], fmt='0.000')
    s.chart(1, list(range(2, 3 + len(T0lines))), r0, r1, 'G4', 'Heat generation and removal', 'T (K)', 'K', names=labs[1:], ymin=0, ymax=80)
    return b, s


b, s = cstr_book('ex_7_3', 'Example 7.3 - Multiple steady states of an adiabatic CSTR', 'Reaction of Example 7.1, ΔTad = 75 K, τ = 10 min', 290, 10, 0,
                 'the intersections of G(T) and R(T) are the steady states: each yellow cell solved with Goal Seek (residual = 0); change T0 and solve again', [280, 290, 300])
b.save()
b, s = cstr_book('pr_7_5', 'Problem 7.5 - Range of space time with three steady states', 'Adiabatic CSTR of Example 7.3 with T0 = 300 K: steady states for τ = 5 min and the limits of the multiplicity',
                 300, 5, 0, 'the limits are the tangency points: G(T) = T − T0 and G′(T) = 1; Solver solves both (two yellow cells per point)', [300])
for lab, g in (('lower', (330, 3.5)), ('upper', (300, 6.6))):
    def F(v):
        T, tau = v; k = kf1(T); dk = k * 70e3 / (R * T**2)
        return [75 * k * tau / (1 + k * tau) - (T - 300), 75 * tau * dk / (1 + k * tau)**2 - 1]
    Tt, tt = fsolve(F, g, xtol=1e-12)
    tg = lab[:2]
    pos = s.rows([('tangency (%s limit): T' % lab, round(Tt, 8), 'K', 'Solver variable', 'Tt_' + tg, 'goal'), ('τ', round(tt, 8), 'min', 'Solver variable', 'taut_' + tg, 'goal'),
                  ('G − (T − T0)', '=dTad*{k}*taut_{g}/(1+{k}*taut_{g})-(Tt_{g}-T0)'.format(k=KT('Tt_' + tg), g=tg), 'K', '= 0', 'g1_' + tg, 'calc', '0.0E+00'),
                  ('G′ − 1', '=dTad*taut_{g}*{k}*Ea/(R_gas*Tt_{g}^2)/(1+{k}*taut_{g})^2-1'.format(k=KT('Tt_' + tg), g=tg), '-', '= 0', 'g2_' + tg, 'calc', '0.0E+00')], fmt='0.0000')
    b.check('taut_' + tg, tt); b.check('g1_' + tg, 0); b.check('g2_' + tg, 0)
b.save()
b, s = cstr_book('pr_7_6', 'Problem 7.6 - Cooled CSTR', 'Reaction of Example 7.1, τ = 10 min, T0 = Tc = 300 K, κ = 1', 300, 10, 1.0,
                 'with cooling the removal line is steeper, (1 + κ)(T − T0): a single steady state at low temperature', [300])
b.save()


# ---------------- Example 7.4, Problem 7.7: cooled PFR (RK4)
def cooled(fname, title, beta, Tcs):
    b = Book(CH, fname, title, 'Reaction of Example 7.1, ΔTad = 75 K, β = Ua/(ρ cp) = %g 1/min, T0 = Tc' % beta,
             [('Tc = ...', 'Eqs. (7.7): dX/dτ = k(T)(1 − X), dT/dτ = ΔTad k(T)(1 − X) − β (T − Tc), solved with RK4 (Δτ = 0.25 min)')])
    for Tc in Tcs:
        tg = 'c%d' % Tc
        s = b.sheet('Tc = %d K' % Tc, '%s - Tc = %d K' % (title, Tc), '')
        pos = s.rows([('R', R, 'J/(mol K)', '', 'R_' + tg, 'in'), ('k at 300 K', 0.010, '1/min', '', 'kr_' + tg, 'in'), ('Ea', 70e3, 'J/mol', '', 'Ea_' + tg, 'in'),
                      ('ΔTad', 75, 'K', '', 'dT_' + tg, 'in'), ('β', beta, '1/min', '', 'be_' + tg, 'in'), ('Tc = T0', Tc, 'K', '', 'Tc_' + tg, 'in'), ('Δτ', 0.25, 'min', '', 'h_' + tg, 'in'),
                      ('hot spot T − Tc', 0, 'K', '', 'hs_' + tg, 'res'), ('τ of the hot spot', 0, 'min', '', 'ths_' + tg, 'res'), ('X at τ = 100 min', 0, '-', '', 'X100_' + tg, 'res')], fmt='0.000')
        k = lambda T: 'kr_{0}*EXP(-Ea_{0}/R_{0}*(1/{1}-1/300))'.format(tg, T)
        r0, r1, L = euler(s, ['τ (min)', 'X', 'T (K)'], [0, '=Tc_' + tg],
                          lambda t, y: ['(%s*(1-%s))' % (k(y[1]), y[0]), '(dT_%s*%s*(1-%s)-be_%s*(%s-Tc_%s))' % (tg, k(y[1]), y[0], tg, y[1], tg)], 'h_' + tg, 800, method='rk4')
        s.ws.cell(pos['hs_' + tg], 2).value = '=MAX(C%d:C%d)-Tc_%s' % (r0, r1, tg)
        s.ws.cell(pos['ths_' + tg], 2).value = '=INDEX(A%d:A%d,MATCH(MAX(C%d:C%d),C%d:C%d,0))' % (r0, r1, r0, r1, r0, r1)
        s.ws.cell(pos['X100_' + tg], 2).value = '=INDEX(B%d:B%d,ROUND(100/h_%s,0)+1)' % (r0, r1, tg)
        s.chart(1, [3], r0, r1, 'F4', 'Temperature', 'τ (min)', 'T (K)', w=12, h=7)
        f = lambda t, y: [kf1(y[1]) * (1 - y[0]), 75 * kf1(y[1]) * (1 - y[0]) - beta * (y[1] - Tc)]
        sol = solve_ivp(f, (0, 200), [0, Tc], max_step=0.05, rtol=1e-10, dense_output=True)
        b.check('hs_' + tg, sol.y[1].max() - Tc, 5e-3); b.check('X100_' + tg, sol.sol(100)[0], 2e-3)
    return b


cooled('ex_7_4', 'Example 7.4 - Parametric sensitivity of a cooled PFR', 0.20, [300, 305, 310, 315, 318]).save()
cooled('pr_7_7', 'Problem 7.7 - Cooled PFR with a larger heat-transfer coefficient', 0.40, [300, 310, 315, 318, 325]).save()


# ---------------- Example 7.5, Problem 7.8: thermal accumulation in the semibatch
def accum(fname, title, tfs, tend):
    b = Book(CH, fname, title, 'Semibatch of Example 5.7: ΔT_acc = (−ΔHr) min(nA, nB)/(ρ cp V), Eq. (7.8); ΔHr = −150 kJ/mol, ρ cp = 4000 kJ/(m3 K)',
             [('feed in ...', 'explicit Euler (Δt = 0.005 h)'), ('Batch', 'all of B at t = 0: ΔT_acc = 50 K at the start')])
    for tf in tfs:
        tg = 'f%d' % tf; n = int(round(tend / 0.005))
        s = b.sheet('feed in %g h' % tf, '%s - feed in %g h' % (title, tf), '')
        pos = s.rows([('k', 2.0, 'm3/(kmol h)', '', 'k_' + tg, 'in'), ('−ΔHr', 150e3, 'kJ/kmol', '', 'dH_' + tg, 'in'), ('ρ cp', 4000, 'kJ/(m3 K)', '', 'rcp_' + tg, 'in'),
                      ('feed time', tf, 'h', '0.5 m3 of B solution at 4 kmol/m3', 'tf_' + tg, 'in'), ('Δt', 0.005, 'h', '', 'dt_' + tg, 'in'),
                      ('max ΔT_acc', 0, 'K', '', 'dTm_' + tg, 'res'), ('time of the maximum', 0, 'h', '', 'tm_' + tg, 'res'), ('XA at the end of the feed', 0, '-', '', 'Xe_' + tg, 'res'),
                      ('XA at the end', 0, '-', '', 'Xl_' + tg, 'res')], fmt='0.000')
        vf = lambda t: 'IF(%s<tf_%s-1E-9,0.5/tf_%s,0)' % (t, tg, tg)
        rV = lambda y: '(k_%s*%s*%s/%s)' % (tg, y[0], y[1], y[2])
        r0, r1, L = euler(s, ['t (h)', 'nA', 'nB', 'V', 'XA', 'ΔT_acc (K)'], [2, 0, 1], lambda t, y: ['(-%s)' % rV(y), '(4*%s-%s)' % (vf(t), rV(y)), vf(t)], 'dt_' + tg, n,
                          extra=[lambda r, t, y: '=1-%s/2' % y[0], lambda r, t, y: '=dH_%s*MIN(%s,%s)/(rcp_%s*%s)' % (tg, y[0], y[1], tg, y[2])])
        s.ws.cell(pos['dTm_' + tg], 2).value = '=MAX(F%d:F%d)' % (r0, r1)
        s.ws.cell(pos['tm_' + tg], 2).value = '=INDEX(A%d:A%d,MATCH(dTm_%s,F%d:F%d,0))' % (r0, r1, tg, r0, r1)
        s.ws.cell(pos['Xe_' + tg], 2).value = '=INDEX(E%d:E%d,ROUND(tf_%s/dt_%s,0)+1)' % (r0, r1, tg, tg)
        s.ws.cell(pos['Xl_' + tg], 2).value = '=E%d' % r1
        s.chart(1, [6], r0, r1, 'J4', 'Potential adiabatic temperature rise', 't (h)', 'ΔT_acc (K)', w=12, h=7)
        def sb(t, y):
            nA, nB, V = y; f_ = 0.5 / tf if t < tf else 0; r_ = 2 * nA * nB / V; return [-r_, 4 * f_ - r_, f_]
        sol = solve_ivp(sb, (0, tend), [2, 0, 1], max_step=0.002, rtol=1e-10, dense_output=True)
        yy = sol.sol(tf); b.check('dTm_' + tg, 150e3 * min(yy[0], yy[1]) / (4000 * yy[2]), 1e-2); b.check('Xe_' + tg, 1 - yy[0] / 2, 1e-2)
    s = b.sheet('Batch', 'Batch: all of B at t = 0', '')
    s.rows([('ΔT_acc at t = 0', '=150000*2/(4000*1.5)', 'K', '', 'dTb', 'res')], fmt='0.0')
    b.check('dTb', 50)
    return b


accum('ex_7_5', 'Example 7.5 - Thermal accumulation in batch and semibatch reactors', [1, 2], 3).save()
accum('pr_7_8', 'Problem 7.8 - Semibatch with the feed over 4 h', [4], 6).save()

# ---------------- Example 7.6: temperature and selectivity of series-parallel reactions (RK4)
b = Book(CH, 'ex_7_6', 'Example 7.6 - Temperature and the maximum of the intermediate', 'A + B -> C, 2 C -> B + D with the Arrhenius parameters of Example 4.22 (Tref = 315 K)',
         [('T = ...', 'PFR Eqs. (4.44) solved with RK4 (Δτ = 0.01 min); maximum of CC from the table')])
for T in (280, 300, 330, 360):
    tg = 't%d' % T
    s = b.sheet('T = %d K' % T, 'Example 7.6 - %d K' % T, '')
    pos = s.rows([('R', R, 'J/(mol K)', '', 'R_' + tg, 'in'), ('T', T, 'K', '', 'T_' + tg, 'in'), ('Tref', 315, 'K', '', 'Tr_' + tg, 'in'),
                  ('k1 ref', 0.689, 'L/(mol min)', '', 'k1r_' + tg, 'in'), ('Ea1', 18.6e3, 'J/mol', '', 'E1_' + tg, 'in'),
                  ('k2 ref', 1.71, 'L/(mol min)', '', 'k2r_' + tg, 'in'), ('Ea2', 30.4e3, 'J/mol', '', 'E2_' + tg, 'in'),
                  ('k1', '=k1r_{0}*EXP(-E1_{0}/R_{0}*(1/T_{0}-1/Tr_{0}))'.format(tg), 'L/(mol min)', '', 'k1_' + tg, 'calc'),
                  ('k2', '=k2r_{0}*EXP(-E2_{0}/R_{0}*(1/T_{0}-1/Tr_{0}))'.format(tg), 'L/(mol min)', '', 'k2_' + tg, 'calc'),
                  ('Δτ', 0.01, 'min', '', 'h_' + tg, 'in'), ('CC max', 0, 'mol/L', '', 'Cm_' + tg, 'res'), ('τ of the maximum', 0, 'min', '', 'tm_' + tg, 'res')], fmt='0.0000')
    r1e = lambda y: '(k1_%s*%s*%s)' % (tg, y[0], y[1]); r2e = lambda y: '(k2_%s*%s^2)' % (tg, y[2])
    r0, r1, L = euler(s, ['τ (min)', 'CA', 'CB', 'CC'], [1, 1, 0], lambda t, y: ['(-%s)' % r1e(y), '(-%s+%s)' % (r1e(y), r2e(y)), '(%s-2*%s)' % (r1e(y), r2e(y))],
                      'h_' + tg, 600, method='rk4')
    s.ws.cell(pos['Cm_' + tg], 2).value = '=MAX(D%d:D%d)' % (r0, r1)
    s.ws.cell(pos['tm_' + tg], 2).value = '=INDEX(A%d:A%d,MATCH(Cm_%s,D%d:D%d,0))' % (r0, r1, tg, r0, r1)
    s.chart(1, [2, 3, 4], r0, r1, 'G4', '%d K' % T, 'τ (min)', 'C (mol/L)', names=['A', 'B', 'C'], w=12, h=7)
    k1, k2 = [kr * np.exp(-E / R * (1 / T - 1 / 315)) for kr, E in zip([0.689, 1.71], [18.6e3, 30.4e3])]
    f = lambda t, C: [-k1 * C[0] * C[1], -k1 * C[0] * C[1] + k2 * C[2]**2, k1 * C[0] * C[1] - 2 * k2 * C[2]**2]
    tt = np.linspace(0, 6, 60001); sol = solve_ivp(f, (0, 6), [1, 1, 0], t_eval=tt, rtol=1e-11, atol=1e-13)
    b.check('Cm_' + tg, sol.y[2].max(), 1e-4); b.check('tm_' + tg, tt[np.argmax(sol.y[2])], 1e-2)
b.save()

# ---------------- Problems 7.3, 7.4, 7.9
b = Book(CH, 'pr_7_3', 'Problem 7.3 - Optimal temperature from Eq. (7.5)', 'Data of Example 7.2: Ef = 50, Eb = 110 kJ/mol, kf(300 K) = 0.05 1/min, KC(300 K) = 100',
         [('Solution', 'conversion at which T_opt = 370 K: Goal Seek (yellow)')])
s = b.sheet('Solution', 'Problem 7.3', 'T_opt = (Eb − Ef)/(R ln(Eb k0b X/(Ef k0f (1 − X)))).')
X370 = 0.3242329307900772
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('Ef', 50e3, 'J/mol', '', 'Ef', 'in'), ('Eb', 110e3, 'J/mol', '', 'Eb', 'in'), ('kf(300 K)', 0.05, '1/min', '', 'kf0', 'in'),
        ('KC(300 K)', 100, '-', '', 'K0', 'in'), ('k0f', '=kf0*EXP(Ef/(R_gas*300))', '1/min', '', 'k0f', 'res', '0.000E+00'),
        ('k0b', '=kf0/K0*EXP(Eb/(R_gas*300))', '1/min', '', 'k0b', 'res', '0.000E+00'),
        ('T_opt at X = 0.5', '=(Eb-Ef)/(R_gas*LN(Eb*k0b*0.5/(Ef*k0f*0.5)))', 'K', '', 'Topt05', 'res', '0.0'),
        ('T_opt at X = 0.8', '=(Eb-Ef)/(R_gas*LN(Eb*k0b*0.8/(Ef*k0f*0.2)))', 'K', '', 'Topt08', 'res', '0.0'),
        ('X with T_opt = 370 K', round(X370, 10), '-', 'Goal Seek variable', 'Xat370', 'goal'),
        ('T_opt − 370', '=(Eb-Ef)/(R_gas*LN(Eb*k0b*Xat370/(Ef*k0f*(1-Xat370))))-370', 'K', 'must be 0', 'e370', 'calc', '0.0E+00')], fmt='0.0000')
b.check('Topt05', 356.57435544); b.check('Topt08', 333.71617831); b.check('e370', 0); b.save()

b = Book(CH, 'pr_7_4', 'Problem 7.4 - A single adiabatic stage for the reaction of Example 7.2', 'T_in = 320 K, ΔTad = 60 K',
         [('Solution', 'maximum conversion where the adiabat meets the equilibrium curve: Goal Seek; τ by the trapezoidal rule')])
s = b.sheet('Solution', 'Problem 7.4', '')
Te08 = brentq(lambda T: Xe72(T) - 0.8, 300, 400); Xm290 = brentq(lambda X: X - Xe72(290 + 60 * X), 0, 1)
pos = s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('kf0', 0.05, '1/min', '', 'kf0', 'in'), ('Ef', 50e3, 'J/mol', '', 'Ef', 'in'), ('K0', 100, '-', '', 'K0', 'in'),
              ('ΔHr', -60e3, 'J/mol', '', 'dHr', 'in'), ('ΔTad', 60, 'K', '', 'dTad', 'in'), ('T in', 320, 'K', '', 'Tin', 'in'),
              ('X max', round(0.6542070706162878, 10), '-', 'Goal Seek variable', 'Xmax', 'goal'),
              ('X − Xe(T in + ΔTad X)', '=Xmax-1/(1+1/(K0*EXP(-dHr/R_gas*(1/(Tin+dTad*Xmax)-1/300))))', '-', 'must be 0', 'e1', 'calc', '0.0E+00'),
              ('T at X max', '=Tin+dTad*Xmax', 'K', '', 'TXm', 'res', '0.0'),
              ('τ to X = 0.60', '=tau60', 'min', 'trapezoidal rule', None, 'res'),
              ('T with Xe = 0.8', round(Te08, 8), 'K', 'Goal Seek variable', 'Te08', 'goal'),
              ('Xe − 0.8', '=1/(1+1/(K0*EXP(-dHr/R_gas*(1/Te08_-1/300))))-0.8', '-', 'must be 0', 'e2', 'calc', '0.0E+00'),
              ('T in for X = 0.8 at equilibrium', '=Te08_-dTad*0.8', 'K', '', 'Tin08', 'res', '0.0'),
              ('X max with T in = 290 K', round(Xm290, 10), '-', 'Goal Seek variable', 'Xm290', 'goal'),
              ('residual', '=Xm290_-1/(1+1/(K0*EXP(-dHr/R_gas*(1/(290+dTad*Xm290_)-1/300))))', '-', 'must be 0', 'e3', 'calc', '0.0E+00')], fmt='0.0000')
KFx = lambda T: 'kf0*EXP(-Ef/R_gas*(1/(%s)-1/300))' % T; Kx = lambda T: '(K0*EXP(-dHr/R_gas*(1/(%s)-1/300)))' % T
N = 120
r0, r1 = s.table(['X', 'T', '1/(r/CA0)', 'τ'], N + 1, [lambda i, r: '=0.6*%d/%d' % (i, N), lambda i, r: '=Tin+dTad*A%d' % r,
                 lambda i, r: '=1/({kf}*((1-A{r})-A{r}/{K}))'.format(kf=KFx('B%d' % r), K=Kx('B%d' % r), r=r),
                 lambda i, r: 0 if i == 0 else '=D%d+(A%d-A%d)*(C%d+C%d)/2' % (r - 1, r, r - 1, r, r - 1)], fmt='0.0000')
s.mark(r1, 4, name='tau60')
b.check('tau60', 2.30174804, 2e-3); b.check('e1', 0); b.check('e2', 0); b.check('e3', 0); b.check('Tin08', 298.3438030); b.save()

b = Book(CH, 'pr_7_9', 'Problem 7.9 - Temperature and selectivity of parallel reactions', 'Ea1 = 80 kJ/mol (desired), Ea2 = 50 kJ/mol, k2/k1 = 1 at 350 K')
s = b.sheet('Solution', 'Problem 7.9', 'k2/k1 = exp((Ea1 − Ea2)/R (1/T − 1/350)); φ = 1/(1 + k2/k1) for reactions of the same order.')
s.rows([('R', R, 'J/(mol K)', '', 'R_gas', 'in'), ('Ea1', 80e3, 'J/mol', '', 'Ea1', 'in'), ('Ea2', 50e3, 'J/mol', '', 'Ea2', 'in')], fmt='0.000')
r0, r1 = s.table(['T (K)', 'k2/k1', 'φ'], 3, [lambda i, r: [320, 350, 380][i], lambda i, r: '=EXP((Ea1_-Ea2_)/R_gas*(1/A%d-1/350))' % r, lambda i, r: '=1/(1+B%d)' % r], fmt='0.0000')
for r in range(r0, r1 + 1): s.ws.cell(r, 1).font = fBlue
b.check("'Solution'!B%d" % r0, 2.62880155); b.check("'Solution'!C%d" % r1, 0.69294386); b.save()
print('chapter 7 done')
