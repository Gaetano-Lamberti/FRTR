"""Excel workbooks of Appendix A3 (Numerical Methods): examples A3.1-A3.5."""
from xl_common import *
import numpy as np

CH = 'chA3'
Rg = 8.314

# ---------------- Example A3.1: Newton-Raphson on the adiabatic CSTR of Example 7.3
b = Book(CH, 'ex_A3_1', 'Example A3.1 - Steady states of an adiabatic CSTR by Newton-Raphson',
         'f(T) = ΔTad kτ/(1 + kτ) − (T − T0) = 0, data of Example 7.3',
         [('Newton', 'one Newton table per first guess: T(n+1) = T(n) − f/f′, Eq. (A3.1). Change the first guess (blue) and watch where it goes')])
s = b.sheet('Newton', 'Example A3.1 - Newton-Raphson iterations', 'Each row is one iteration; the last T is the steady state (pink).')
s.rows([('k at 300 K', 0.010, '1/s', '', 'kref', 'in'), ('Ea', 70e3, 'J/mol', '', 'Ea', 'in'),
        ('ΔTad', 75.0, 'K', '', 'dTad', 'in'), ('τ', 10.0, 's', '', 'tau', 'in'), ('T0 (feed)', 290.0, 'K', '', 'Tfeed', 'in'),
        ('R', Rg, 'J/(mol K)', '', 'Rgas', 'in')])
kf = 'kref*EXP(-Ea/Rgas*(1/%s-1/300))'
k_ = lambda T: 0.010 * np.exp(-70e3 / Rg * (1 / T - 1 / 300))
f_ = lambda T: 75 * k_(T) * 10 / (1 + k_(T) * 10) - (T - 290)
fp_ = lambda T: 75 * 10 * k_(T) * 70e3 / (Rg * T**2) / (1 + k_(T) * 10)**2 - 1
for j, T0g in enumerate((300.0, 370.0, 330.0)):
    s.section('First guess %d' % (j + 1))
    r0, r1 = s.table(['n', 'T (K)', 'k (1/s)', 'f(T) (K)', "f′(T) (-)", 'T − f/f′ (K)'], 7, [
        lambda i, r: i, lambda i, r: '=F%d' % (r - 1), lambda i, r: '=' + kf % ('B%d' % r),
        lambda i, r: '=dTad*C%d*tau/(1+C%d*tau)-(B%d-Tfeed)' % (r, r, r),
        lambda i, r: '=dTad*tau*C%d*Ea/(Rgas*B%d^2)/(1+C%d*tau)^2-1' % (r, r, r),
        lambda i, r: '=B%d-D%d/E%d' % (r, r, r)], fmt=['0', '0.0000', '0.000000', '0.00000', '0.0000', '0.0000'],
        first=[None, T0g, None, None, None, None])
    s.mark(r1, 2, 'res', 'Tss%d' % (j + 1))
    s.rows([('conversion X = (T − T0)/ΔTad', '=(Tss%d-Tfeed)/dTad' % (j + 1), '-', '', 'Xss%d' % (j + 1), 'res', '0.000')], head=False)
    T = T0g
    for n in range(6): T = T - f_(T) / fp_(T)
    b.check('Tss%d' % (j + 1), T); b.check('Xss%d' % (j + 1), (T - 290) / 75)
s.widths({'A': 30, 'B': 14, 'C': 14, 'D': 14, 'E': 14, 'F': 14})
b.save()

# ---------------- Example A3.2: finite differences
b = Book(CH, 'ex_A3_2', 'Example A3.2 - Rates from concentrations by finite differences',
         'first order, k = 0.2 1/min, error-free data sampled every 2 min',
         [('Differences', 'backward, forward (Eq. A3.2) and centered (Eq. A3.3) differences compared with the exact rate k CA')])
s = b.sheet('Differences', 'Example A3.2 - Backward, forward and centered differences', 'Change Δt (blue) to see how the error grows with the sampling interval.')
s.rows([('k', 0.2, '1/min', 'used only to generate the data and the exact rate', 'kr', 'in'), ('Δt', 2.0, 'min', 'sampling interval', 'dt', 'in')])
n = 6
r0, r1 = s.table(['t (min)', 'CA (mol/L)', 'backward', 'forward', 'centered', 'exact k CA', 'error centered (%)'], n, [
    lambda i, r: '=%d*dt' % i, lambda i, r: '=EXP(-kr*A%d)' % r,
    lambda i, r: '=-(B%d-B%d)/dt' % (r, r - 1) if i > 0 else '',
    lambda i, r: '=-(B%d-B%d)/dt' % (r + 1, r) if i < n - 1 else '',
    lambda i, r: '=-(B%d-B%d)/(2*dt)' % (r + 1, r - 1) if 0 < i < n - 1 else '',
    lambda i, r: '=kr*B%d' % r, lambda i, r: '=100*(E%d/F%d-1)' % (r, r) if 0 < i < n - 1 else ''],
    fmt=['0.0', '0.0000', '0.0000', '0.0000', '0.0000', '0.0000', '0.0'])
s.note('Rates in mol/(L min). The backward difference is the rate at the middle of the interval, not at its end: it lags behind.')
C = np.exp(-0.2 * np.arange(0, 10.1, 2))
for i in range(1, 5):
    b.check("'Differences'!E%d" % (r0 + i), -(C[i + 1] - C[i - 1]) / 4)
b.check("'Differences'!C%d" % (r0 + 1), -(C[1] - C[0]) / 2); b.check("'Differences'!D%d" % r0, -(C[1] - C[0]) / 2)
s.chart(1, [3, 4, 5, 6], r0, r1, 'I4', 'Rate estimates', 't (min)', 'rate (mol/(L min))', names=['backward', 'forward', 'centered', 'exact'], marker=False)
b.save()

# ---------------- Example A3.3: explicit Euler, second-order batch
b = Book(CH, 'ex_A3_3', "Example A3.3 - Euler's method for a second-order batch reaction",
         'dCA/dt = −k CA², k = 0.5 L/(mol min), CA0 = 1 mol/L, up to 4 min',
         [('h = 1, h = 0.5, h = 0.1', 'one sheet per step size: CA(n+1) = CA(n) + h f(CA(n)), Eq. (A3.5), with the exact CA0/(1 + k CA0 t)')])
for sh, h in (('h = 1', 1.0), ('h = 0.5', 0.5), ('h = 0.1', 0.1)):
    tag = {1.0: 'A', 0.5: 'B', 0.1: 'C'}[h]
    s = b.sheet(sh, 'Example A3.3 - Euler with h = %g min' % h, 'The error at 4 min halves (roughly) when h halves: Euler is first order.')
    s.rows([('k', 0.5, 'L/(mol min)', '', 'kr' + tag, 'in'), ('CA0', 1.0, 'mol/L', '', 'CAz' + tag, 'in'),
            ('h', h, 'min', 'step size (the number of rows is fixed: 4 min / h)', 'h' + tag, 'in')])
    n = int(round(4 / h))
    r0, r1, L = euler(s, ['t (min)', 'CA Euler', 'CA exact', 'error'], ['=CAz' + tag], lambda t, y: ['(-kr%s*%s^2)' % (tag, y[0])], 'h' + tag, n,
                      extra=[lambda r, t, y: '=CAz%s/(1+kr%s*CAz%s*%s)' % (tag, tag, tag, t), lambda r, t, y: '=B%d-C%d' % (r, r)])
    s.mark(r1, 2, 'res', 'CAend' + tag)
    s.chart(1, [2, 3], r0, r1, 'G4', 'CA vs t, h = %g min' % h, 't (min)', 'CA (mol/L)', names=['Euler', 'exact'])
    C_ = 1.0
    for i in range(n): C_ = C_ - h * 0.5 * C_**2
    b.check('CAend' + tag, C_)
b.save()

# ---------------- Example A3.4: rectangles and trapezoids
b = Book(CH, 'ex_A3_4', 'Example A3.4 - Space time of a first-order PFR by rectangles and trapezoids',
         'k τ = ∫ dX/(1 − X) from 0 to 0.9 (exact ln 10 = 2.3026)',
         [('h = 0.1, h = 0.05, h = 0.01', 'one sheet per step: left and right rectangles (Eq. A3.7) and trapezoids (Eq. A3.8)')])
for sh, h, tag in (('h = 0.1', 0.1, 'A'), ('h = 0.05', 0.05, 'B'), ('h = 0.01', 0.01, 'C')):
    n = int(round(0.9 / h))
    s = b.sheet(sh, 'Example A3.4 - Integration with h = %g' % h, 'Rectangles bracket the integral; trapezoids are much closer to it.')
    s.rows([('X final', 0.9, '-', '', 'Xf' + tag, 'in'), ('h', '=Xf%s/%d' % (tag, n), '-', 'X final / number of intervals (%d)' % n, 'hh' + tag, 'calc')])
    s.r += 7
    r0, r1 = s.table(['X', 'f = 1/(1 − X)'], n + 1, [lambda i, r: '=%d*hh%s' % (i, tag), lambda i, r: '=1/(1-A%d)' % r], fmt=['0.00', '0.0000'])
    keep = s.r; s.r = 8
    X = np.linspace(0, 0.9, n + 1); f = 1 / (1 - X)
    s.rows([('kτ, left rectangles', '=hh%s*SUM(B%d:B%d)' % (tag, r0, r1 - 1), '-', 'h (f0 + … + f(n−1))', 'left' + tag, 'res'),
            ('kτ, right rectangles', '=hh%s*SUM(B%d:B%d)' % (tag, r0 + 1, r1), '-', 'h (f1 + … + fn)', 'right' + tag, 'res'),
            ('kτ, trapezoids', '=hh%s*(SUM(B%d:B%d)-(B%d+B%d)/2)' % (tag, r0, r1, r0, r1), '-', 'h (f0/2 + f1 + … + fn/2)', 'trap' + tag, 'res'),
            ('kτ, exact', '=-LN(1-Xf%s)' % tag, '-', '−ln(1 − X)', None, 'calc')], head=False, fmt='0.0000')
    s.r = keep
    s.chart(1, [2], r0, r1, 'F4', 'Integrand', 'X', '1/(1 − X)')
    b.check('left' + tag, h * f[:-1].sum()); b.check('right' + tag, h * f[1:].sum()); b.check('trap' + tag, np.trapezoid(f, X) if hasattr(np, 'trapezoid') else np.trapz(f, X))
b.save()

# ---------------- Example A3.5: linear regression, Arrhenius plot
T = [310, 320, 330, 340, 350.]; k = [0.00765, 0.01862, 0.05205, 0.11849, 0.28933]
b = Book(CH, 'ex_A3_5', 'Example A3.5 - Activation energy from an Arrhenius plot by linear regression',
         'ln k = ln k0 − (Ea/R)(1/T), rate constants of Example 4.21',
         [('Regression', 'slope and intercept from Eq. (A3.10) by hand, and the same with LINEST (REGR.LIN), with the 95% interval of Ea')])
s = b.sheet('Regression', 'Example A3.5 - Arrhenius plot', 'x = 1/T, y = ln k: change the data (blue) to fit your own.')
s.rows([('R', Rg, 'J/(mol K)', '', 'Rgas', 'in')])
r0, r1 = s.table(['T (K)', 'k (1/min)', 'x = 1/T (1/K)', 'y = ln k', '(x − x̄)²', '(x − x̄)(y − ȳ)', 'fitted y'], 5, [
    lambda i, r: T[i], lambda i, r: k[i], lambda i, r: '=1/A%d' % r, lambda i, r: '=LN(B%d)' % r,
    lambda i, r: '=(C%d-xbar)^2' % r, lambda i, r: '=(C%d-xbar)*(D%d-ybar)' % (r, r), lambda i, r: '=aa+bb*C%d' % r],
    fmt=['0', '0.00000', '0.000000E+00', '0.0000', '0.000E+00', '0.000E+00', '0.0000'])
for r in range(r0, r1 + 1): s.ws.cell(r, 1).font = fBlue; s.ws.cell(r, 2).font = fBlue
X_ = "'Regression'!$C$%d:$C$%d" % (r0, r1); Y_ = "'Regression'!$D$%d:$D$%d" % (r0, r1)
s.section('By hand, Eq. (A3.10)')
s.rows([('x̄', '=AVERAGE(%s)' % X_, '1/K', '', 'xbar', 'calc', '0.000000E+00'), ('ȳ', '=AVERAGE(%s)' % Y_, '-', '', 'ybar', 'calc', '0.0000'),
        ('Sxx', '=SUM(E%d:E%d)' % (r0, r1), '', '', 'Sxx', 'calc', '0.0000E+00'), ('Sxy', '=SUM(F%d:F%d)' % (r0, r1), '', '', 'Sxy', 'calc', '0.0000E+00'),
        ('slope b', '=Sxy/Sxx', 'K', 'b = Sxy/Sxx = −Ea/R', 'bb', 'res', '0'), ('intercept a', '=ybar-bb*xbar', '-', 'a = ȳ − b x̄ = ln k0', 'aa', 'res', '0.00')], head=False)
s.section('With LINEST (REGR.LIN)')
L = 'LINEST(%s,%s,TRUE,TRUE)' % (Y_, X_)
s.rows([('slope (LINEST)', '=INDEX(%s,1,1)' % L, 'K', 'same as by hand', 'bL', 'calc', '0'),
        ('standard error of the slope', '=INDEX(%s,2,1)' % L, 'K', '', 'sb', 'calc', '0'),
        ('R²', '=INDEX(%s,3,1)' % L, '-', '', 'Rsq', 'res', '0.0000'),
        ('t (95%, n − 2 = 3)', '=TINV(0.05,COUNT(%s)-2)' % X_, '-', 'INV.T.2T in recent Excel', 'tq', 'calc', '0.000'),
        ('Ea', '=-bb*Rgas/1000', 'kJ/mol', '', 'EakJ', 'res', '0.0'), ('± (95%)', '=tq*sb*Rgas/1000', 'kJ/mol', '', 'dEa', 'res', '0.0'),
        ('k0', '=EXP(aa)', '1/min', '', 'kzero', 'res', '0.00E+00')], head=False)
s.chart(3, [4, 7], r0, r1, 'J4', 'Arrhenius plot', '1/T (1/K)', 'ln k', names=['data', 'fit'])
s.widths({'C': 14, 'E': 13, 'F': 15})
x = 1 / np.array(T); y = np.log(k); bb, aa = np.polyfit(x, y, 1)
SSE = ((y - aa - bb * x)**2).sum(); sb = np.sqrt(SSE / 3 / ((x - x.mean())**2).sum())
from scipy import stats
b.check('bb', bb); b.check('aa', aa); b.check('EakJ', -bb * Rg / 1e3); b.check('dEa', stats.t.ppf(0.975, 3) * sb * Rg / 1e3)
b.check('Rsq', 1 - SSE / ((y - y.mean())**2).sum()); b.check('kzero', np.exp(aa))
b.save()
print('Appendix A3 workbooks written')
