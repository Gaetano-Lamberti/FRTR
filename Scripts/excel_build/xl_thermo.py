"""Thermodynamic data of Appendix A1 in a sheet: ΔHf°, ΔGf°, S° and the Aly-Lee heat capacity, with formula builders.

    th = Thermo(book, DATA, SP)           DATA[sp] = (dHf kJ/mol, dGf kJ/mol, S J/(mol K), (C1..C5))
    th.cp('EB', 'T')  -> text of cp(T) in J/(mol K)
    th.H('EB', 'T')   -> text of H(T) = ΔHf° + ∫cp dT in J/mol
    th.S('EB', 'T')   -> text of S(T) in J/(mol K)
"""
from xl_common import *


class Thermo:
    def __init__(self, b, DATA, SP, sheet='Thermo'):
        self.SP = SP
        s = b.sheet(sheet, 'Thermodynamic data (Appendix A1)', 'cp = C1 + C2 [(C3/T)/sinh(C3/T)]² + C4 [(C5/T)/cosh(C5/T)]² (Aly-Lee); reference 298.15 K.')
        s.header(['species', 'ΔHf° (kJ/mol)', 'ΔGf° (kJ/mol)', 'S° (J/(mol K))', 'C1', 'C2', 'C3', 'C4', 'C5', '∫cp dT at 298.15 K', '∫cp/T dT at 298.15 K'])
        r = s.r
        for i, sp in enumerate(SP):
            h, g, s0, c = DATA[sp]
            vals = [sp, h, g, s0] + list(c)
            for j, v in enumerate(vals):
                cell = s.ws.cell(r + i, 1 + j, v); cell.font = fBlue if j else fB; cell.border = BOX
            tag = self.tag(sp)
            for j, nm in enumerate(['hf', 'gf', 's0', 'c1', 'c2', 'c3', 'c4', 'c5']):
                b.name('%s_%s' % (nm, tag), "'%s'!$%s$%d" % (sheet, 'BCDEFGHI'[j], r + i))
            s.ws.cell(r + i, 10, '=' + self.Hint(sp, 298.15)).number_format = '0.00'
            s.ws.cell(r + i, 11, '=' + self.Sint(sp, 298.15)).number_format = '0.0000'
            b.name('hi_' + tag, "'%s'!$J$%d" % (sheet, r + i)); b.name('si_' + tag, "'%s'!$K$%d" % (sheet, r + i))
        s.r = r + len(SP) + 1
        s.widths({'J': 18, 'K': 18})
        self.s = s

    @staticmethod
    def tag(sp):
        return sp.replace('2', 'two').replace('3', 'three').replace('4', 'four') if False else sp

    def c(self, sp):
        t = self.tag(sp); return ['%s_%s' % (n, t) for n in ('c1', 'c2', 'c3', 'c4', 'c5')]

    def cp(self, sp, T):
        C1, C2, C3, C4, C5 = self.c(sp)
        return '({1}+{2}*(({3}/{0})/SINH({3}/{0}))^2+{4}*(({5}/{0})/COSH({5}/{0}))^2)'.format(T, C1, C2, C3, C4, C5)

    def Hint(self, sp, T):
        C1, C2, C3, C4, C5 = self.c(sp)
        return '({1}*{0}+{2}*{3}/TANH({3}/{0})-{4}*{5}*TANH({5}/{0}))'.format(T, C1, C2, C3, C4, C5)

    def Sint(self, sp, T):
        C1, C2, C3, C4, C5 = self.c(sp)
        return ('({1}*LN({0})+{2}*(({3}/{0})/TANH({3}/{0})-LN(SINH({3}/{0})))-{4}*(({5}/{0})*TANH({5}/{0})-LN(COSH({5}/{0}))))'
                .format(T, C1, C2, C3, C4, C5))

    def H(self, sp, T):
        t = self.tag(sp); return '(hf_%s*1000+%s-hi_%s)' % (t, self.Hint(sp, T), t)

    def S(self, sp, T):
        t = self.tag(sp); return '(s0_%s+%s-si_%s)' % (t, self.Sint(sp, T), t)

    def dH(self, nu, T):
        return '(' + '+'.join('%g*%s' % (v, self.H(sp, T)) for sp, v in zip(self.SP, nu) if v) + ')'

    def dG(self, nu, T):
        return '(' + '+'.join('%g*(%s-%s*%s)' % (v, self.H(sp, T), T, self.S(sp, T)) for sp, v in zip(self.SP, nu) if v) + ')'

    def K(self, nu, T, R='8.314'):
        return 'EXP(-%s/(%s*%s))' % (self.dG(nu, T), R, T)
