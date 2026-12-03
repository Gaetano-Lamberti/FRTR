"""Shared tools to build the Excel workbooks of "From Reactions to Reactors" (style of Case81_HI.xlsx).

Every workbook solves one example or problem with live formulas:
  blue text   = data typed in (change them to explore the problem)
  yellow cell = variable cell of Goal Seek or Solver (already contains the solution)
  pink cell   = result
Named cells (Formulas > Name Manager) make the formulas readable: =k*C_A0^2 instead of =B5*B7^2.

    from xl_common import Book
    b = Book('ch05', 'ex_5_1', 'Example 5.1 - ...', 'one line on what the workbook does')
    s = b.sheet('Solution', 'title of the sheet', 'how to use it')
    s.rows([('k', 0.2, '1/min', 'rate constant', 'k', 'in'), ...])
    b.check('tau', 11.5)                 # value expected from the Python script (verification)
    b.save()
"""
import os, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.utils import get_column_letter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
F = 'Arial'
fN = Font(name=F, size=10); fB = Font(name=F, size=10, bold=True); fBlue = Font(name=F, size=10, color='0000FF')
fH = Font(name=F, size=13, bold=True, color='1F2A5C'); fW = Font(name=F, size=10, bold=True, color='FFFFFF')
fI = Font(name=F, size=9, italic=True, color='666666'); fS = Font(name=F, size=11, bold=True, color='1F2A5C')
YEL = PatternFill('solid', fgColor='FFFF00'); HEAD = PatternFill('solid', fgColor='1F2A5C')
RES = PatternFill('solid', fgColor='FCE4E8'); GRY = PatternFill('solid', fgColor='F2F2F2')
thin = Side(style='thin', color='BFBFBF'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
LINE = ['1F2A5C', 'C8102E', '2E8B57', 'E69500', '7F7F7F', '6A3D9A']


class Book:
    def __init__(self, chapter, fname, title, subtitle, notes=()):
        self.wb = Workbook(); self.ch, self.fname = chapter, fname
        self.checks = {}; self.solver = []
        ws = self.wb.active; ws.title = 'Read me'
        ws['A1'] = title; ws['A1'].font = fH
        ws['A2'] = subtitle; ws['A2'].font = fI
        r = 4
        for a, b_ in [('Colour code', None), ('blue text', 'data typed in: change them to explore the problem'),
                      ('yellow cell', 'variable cell of Goal Seek or Solver (already contains the solution)'),
                      ('pink cell', 'result'), ('', None)] + [('Sheets / notes', None)] + list(notes):
            c = ws.cell(r, 1, a); c.font = fB if b_ is None else fN
            if a == 'blue text': c.font = fBlue
            if a == 'yellow cell': c.fill = YEL
            if a == 'pink cell': c.fill = RES
            if b_: ws.cell(r, 2, b_).font = fN
            r += 1
        ws.cell(r + 1, 1, 'From Reactions to Reactors (G. Lamberti). Python version: ../%s/%s.py' % (
            'examples' if fname.startswith(('ex', 'case')) else 'problems', fname)).font = fI
        ws.column_dimensions['A'].width = 18; ws.column_dimensions['B'].width = 110
        ws.sheet_view.showGridLines = False

    def name(self, n, ref):
        import re
        if re.fullmatch(r'[A-Za-z]{1,3}[0-9]+', n) or re.fullmatch(r'[RrCc][0-9]*[RrCc]?[0-9]*', n):
            # looks like a cell reference (k1, T2, dH1): not a valid Excel name -> k1_ (formulas are translated in save)
            if not any(ch.islower() for ch in n) and int(re.sub(r'[^0-9]', '', n) or 0) > 3:
                raise ValueError('%s could be a real cell reference in the formulas: choose another name' % n)
            self.mangle = getattr(self, 'mangle', {}); self.mangle[n] = n + '_'; n = n + '_'
        low = {k.lower(): k for k in self.wb.defined_names}
        if n.lower() in low and low[n.lower()] != n:
            raise ValueError('names are case-insensitive in Excel: %s clashes with %s' % (n, low[n.lower()]))
        if n.lower() in low and n in self.wb.defined_names and self.wb.defined_names[n].attr_text != ref:
            raise ValueError('name %s defined twice' % n)
        self.wb.defined_names[n] = DefinedName(n, attr_text=ref)

    def sheet(self, name, title, sub=''):
        ws = self.wb.create_sheet(name)
        ws['A1'] = title; ws['A1'].font = fH
        ws['A2'] = sub; ws['A2'].font = fI
        ws.sheet_view.showGridLines = False
        return Sheet(self, ws)

    def check(self, name, value, tol=1e-3):
        """record the value that the cell (defined name or 'Sheet'!B5) must take, from the Python solution"""
        self.checks[name] = (float(value), tol)

    def goal(self, kind, set_cell, by_cell, to=0.0, sheet=None):
        """record a Goal Seek / Solver instruction (shown in the Read me sheet)"""
        self.solver.append((kind, set_cell, by_cell, to))

    def solver_model(self, ws, obj, adj, typ=2, cons=()):
        """store an Excel Solver model in the sheet (min: typ=2, max: typ=1, value: typ=3);
        cons = [(cell, rel, rhs)] with rel 1 '<=', 2 '=', 3 '>='"""
        sn = {'solver_adj': adj, 'solver_opt': obj, 'solver_typ': str(typ), 'solver_val': '0', 'solver_num': str(len(cons)),
              'solver_eng': '1', 'solver_neg': '1', 'solver_ver': '3', 'solver_pre': '0.000001', 'solver_cvg': '0.0001'}
        for i, (lhs, rel, rhs) in enumerate(cons, 1):
            sn['solver_lhs%d' % i] = lhs; sn['solver_rel%d' % i] = str(rel); sn['solver_rhs%d' % i] = str(rhs)
        for k, v in sn.items():
            ws.defined_names[k] = DefinedName(k, attr_text=v, hidden=True)

    def save(self):
        import re
        mg = getattr(self, 'mangle', {})
        if mg:
            pat = re.compile(r'(?<![A-Za-z0-9_$!."\'])(' + '|'.join(sorted(map(re.escape, mg), key=len, reverse=True)) + r')(?![A-Za-z0-9_(])')
            for ws in self.wb.worksheets:
                for row in ws.iter_rows():
                    for c in row:
                        if isinstance(c.value, str) and c.value.startswith('=') and c.data_type == 'f':
                            c.value = pat.sub(lambda m: mg[m.group(1)], c.value)
            self.checks = {mg.get(k, k): v for k, v in self.checks.items()}
        d = os.path.join(ROOT, self.ch, 'excel'); os.makedirs(d, exist_ok=True)
        from openpyxl.workbook.properties import CalcProperties
        self.wb.calculation = CalcProperties(fullCalcOnLoad=True)
        p = os.path.join(d, self.fname + '.xlsx'); self.wb.save(p)
        ck = os.path.join(ROOT, 'excel_build', 'checks.json')
        allc = json.load(open(ck)) if os.path.exists(ck) else {}
        allc['%s/excel/%s.xlsx' % (self.ch, self.fname)] = self.checks
        json.dump(allc, open(ck, 'w'), indent=1, sort_keys=True)
        return p


class Sheet:
    def __init__(self, book, ws):
        self.b, self.ws, self.r = book, ws, 4

    def ref(self, row, col=2):
        return "'%s'!$%s$%d" % (self.ws.title, get_column_letter(col), row)

    def section(self, text):
        self.r += 0 if self.r == 4 else 1
        self.ws.cell(self.r, 1, text).font = fS; self.r += 1

    def rows(self, data, fmt='General', head=True):
        """data: (label, value_or_formula, unit, note, name, kind); kind 'in', 'calc', 'goal', 'res'.
        Returns {name or label: row}."""
        ws = self.ws
        if head:
            self.header(['Quantity', 'Value', 'Unit', 'Note'])
        pos = {}
        for item in data:
            lab, val, unit, note, nm, kind = item[:6]; f_ = item[6] if len(item) > 6 else fmt
            r = self.r
            ws.cell(r, 1, lab).font = fN
            c = ws.cell(r, 2, val); ws.cell(r, 3, unit).font = fN; n4 = ws.cell(r, 4, note); n4.font = fI
            if isinstance(note, str) and note.startswith('='): n4.data_type = 's'   # text, not a formula
            if val is not None and lab != '':
                c.font = fBlue if kind in ('in', 'goal') else (fB if kind == 'res' else fN)
                if kind == 'goal': c.fill = YEL
                if kind == 'res': c.fill = RES
                c.border = BOX; c.alignment = Alignment(horizontal='right')
                c.number_format = f_ if not isinstance(val, (int, float)) or kind != 'in' else 'General'
            if nm:
                self.b.name(nm, self.ref(r)); pos[nm] = r
            pos[lab] = r
            self.r += 1
        self.widths({'A': 30, 'B': 15, 'C': 13, 'D': 48})
        return pos

    def header(self, labels, col=1, row=None):
        r = row or self.r
        for j, l in enumerate(labels):
            c = self.ws.cell(r, col + j, l); c.font = fW; c.fill = HEAD
            c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = BOX
        if row is None:
            self.r += 1

    def table(self, labels, nrows, cols, col=1, fmt='0.0000', name_cols=None, first=None):
        """a column table; cols[j](i, r) returns the value/formula of column j in data row i (sheet row r).
        first[j] (optional) replaces the formula of the first row. Returns (first row, last row)."""
        self.header(labels, col=col)
        r0 = self.r
        for i in range(nrows):
            r = r0 + i
            for j, f in enumerate(cols):
                v = first[j] if (first and i == 0 and first[j] is not None) else f(i, r)
                c = self.ws.cell(r, col + j, v); c.font = fN; c.border = BOX
                c.number_format = fmt[j] if isinstance(fmt, (list, tuple)) else fmt
                if isinstance(v, (int, float)) and i == 0 and first and first[j] is not None: c.font = fBlue
        self.r = r0 + nrows + 1
        if name_cols:
            for j, n in name_cols.items():
                L = get_column_letter(col + j)
                self.b.name(n, "'%s'!$%s$%d:$%s$%d" % (self.ws.title, L, r0, L, r0 + nrows - 1))
        for j in range(len(labels)):
            L = get_column_letter(col + j)
            if (self.ws.column_dimensions[L].width or 0) < 13: self.ws.column_dimensions[L].width = 13
        return r0, r0 + nrows - 1

    def mark(self, row, col=2, kind='res', name=None):
        c = self.ws.cell(row, col)
        if kind == 'res': c.fill = RES; c.font = fB
        if kind == 'goal': c.fill = YEL; c.font = fBlue
        if name: self.b.name(name, self.ref(row, col))

    def note(self, text, row=None, col=1):
        r = row or self.r
        self.ws.cell(r, col, text).font = fI
        if row is None: self.r += 1

    def widths(self, w):
        for c, x in w.items():
            if (self.ws.column_dimensions[c].width or 0) < x: self.ws.column_dimensions[c].width = x

    def chart(self, xcol, ycols, r0, r1, anchor, title, xt, yt, names=None, log=None, w=15, h=8, xmin=None, xmax=None, ymin=None, ymax=None, marker=False):
        """scatter chart with lines: xcol, ycols are column numbers (1 = A)"""
        ch = ScatterChart(); ch.title = title; ch.style = 13; ch.x_axis.title = xt; ch.y_axis.title = yt
        for k, yc in enumerate(ycols):
            s = Series(Reference(self.ws, min_col=yc, min_row=r0, max_row=r1), Reference(self.ws, min_col=xcol, min_row=r0, max_row=r1),
                       title=(names[k] if names else None))
            if marker:
                s.marker.symbol = 'circle'; s.marker.size = 5; s.graphicalProperties.line.noFill = True
                s.marker.graphicalProperties.solidFill = LINE[k % 6]
            else:
                s.marker.symbol = 'none'; s.graphicalProperties.line.solidFill = LINE[k % 6]; s.graphicalProperties.line.width = 22000
            ch.series.append(s)
        if not names or len(ycols) == 1: ch.legend = None
        for ax, lo, hi in ((ch.x_axis, xmin, xmax), (ch.y_axis, ymin, ymax)):
            if lo is not None: ax.scaling.min = lo
            if hi is not None: ax.scaling.max = hi
        if log == 'y': ch.y_axis.scaling.logBase = 10
        if log == 'x': ch.x_axis.scaling.logBase = 10
        ch.x_axis.delete = False; ch.y_axis.delete = False; ch.height = h; ch.width = w
        ch.x_axis.number_format = 'General'; ch.y_axis.number_format = 'General'
        self.ws.add_chart(ch, anchor)
        return ch


# ------------------------------------------------------------------ matrices (no array formulas: plain cell formulas)
def matrix(s, M, rlab, clab, title=None, kind='in', fmt='General'):
    """write matrix M (numbers or formula strings) at the current row of sheet s; returns {(i, j): 'B5'}"""
    ws = s.ws
    if title: ws.cell(s.r, 1, title).font = fB; s.r += 1
    s.header([''] + list(clab))
    pos = {}
    for i, lab in enumerate(rlab):
        ws.cell(s.r, 1, lab).font = fB
        for j in range(len(clab)):
            v = M[i][j]; c = ws.cell(s.r, 2 + j, v); c.border = BOX; c.number_format = fmt
            c.font = fBlue if kind == 'in' else fN
            if kind == 'res': c.fill = RES
            pos[i, j] = '%s%d' % (get_column_letter(2 + j), s.r)
        s.r += 1
    s.r += 1
    return pos


def matmul(s, A, B, n, m, p, rlab, clab, title=None):
    """C = A B with A n x m, B m x p given as position dicts; returns the positions of C"""
    M = [['=' + '+'.join('%s*%s' % (A[i, k], B[k, j]) for k in range(m)) for j in range(p)] for i in range(n)]
    return matrix(s, M, rlab, clab, title, kind='res')


def det_formula(pos, rows, cols):
    """MDETERM is not usable on scattered cells: explicit determinant for 2x2 and 3x3"""
    a = [[pos[i, j] for j in cols] for i in rows]
    if len(rows) == 2:
        return '=%s*%s-%s*%s' % (a[0][0], a[1][1], a[0][1], a[1][0])
    return ('=%s*(%s*%s-%s*%s)-%s*(%s*%s-%s*%s)+%s*(%s*%s-%s*%s)' % (
        a[0][0], a[1][1], a[2][2], a[1][2], a[2][1], a[0][1], a[1][0], a[2][2], a[1][2], a[2][0],
        a[0][2], a[1][0], a[2][1], a[1][1], a[2][0]))


def euler(s, labels, y0, rhs, dt, n, extra=(), col=1, t0=0, fmt='0.0000', method='euler'):
    """explicit Euler (or RK4) table: columns t, y1..ym, then extra columns.
    rhs(t, ys) returns the derivative expressions (text) from the cell texts t, ys;
    extra[j](r, tcell, ycells) returns the formula of an extra column at row r. dt: name or number (text).
    Returns (first row, last row, column letters of t and y)."""
    m = len(y0)
    L = [get_column_letter(col + j) for j in range(1 + m + len(extra))]
    s.header(labels, col=col)
    r0 = s.r
    for i in range(n + 1):
        r = r0 + i
        if i == 0:
            vals = [t0] + list(y0)
        else:
            p = r - 1; tp = '%s%d' % (L[0], p); yp = ['%s%d' % (L[1 + j], p) for j in range(m)]
            if method == 'euler':
                d = rhs(tp, yp)
                vals = ['=%s+%s' % (tp, dt)] + ['=%s+%s*%s' % (yp[j], dt, d[j]) for j in range(m)]
            else:   # classical RK4
                k1 = rhs(tp, yp)
                y2 = ['(%s+%s/2*%s)' % (yp[j], dt, k1[j]) for j in range(m)]; k2 = rhs('(%s+%s/2)' % (tp, dt), y2)
                y3 = ['(%s+%s/2*%s)' % (yp[j], dt, k2[j]) for j in range(m)]; k3 = rhs('(%s+%s/2)' % (tp, dt), y3)
                y4 = ['(%s+%s*%s)' % (yp[j], dt, k3[j]) for j in range(m)]; k4 = rhs('(%s+%s)' % (tp, dt), y4)
                vals = ['=%s+%s' % (tp, dt)] + ['=%s+%s/6*(%s+2*%s+2*%s+%s)' % (yp[j], dt, k1[j], k2[j], k3[j], k4[j]) for j in range(m)]
        tc = '%s%d' % (L[0], r); yc = ['%s%d' % (L[1 + j], r) for j in range(m)]
        vals += [f(r, tc, yc) for f in extra]
        for j, v in enumerate(vals):
            c = s.ws.cell(r, col + j, v); c.number_format = fmt; c.font = fBlue if (i == 0 and j <= m) else fN; c.border = BOX
    s.r = r0 + n + 2
    return r0, r0 + n, L


def rk4cols(s, labels, y0, rhs, dt, n, extra=(), col=1, t0=0, fmt='0.00000', klabels=True):
    """classical RK4 with the stage slopes in their own columns (short formulas, no nesting).
    Layout: t, y1..ym, extra columns, then k1(m) k2(m) k3(m) k4(m). rhs(t, ys) -> list of expressions.
    Returns (first row, last row, letters of t and y)."""
    m = len(y0); ne = len(extra)
    Lt = get_column_letter(col); Ly = [get_column_letter(col + 1 + j) for j in range(m)]
    Le = [get_column_letter(col + 1 + m + j) for j in range(ne)]
    Lk = [[get_column_letter(col + 1 + m + ne + q * m + j) for j in range(m)] for q in range(4)]
    heads = list(labels) + ['k%d %s' % (q + 1, labels[1 + j]) for q in range(4) for j in range(m)]
    s.header(heads, col=col)
    r0 = s.r
    for i in range(n + 1):
        r = r0 + i; ws = s.ws
        if i == 0:
            vals_t = t0; vals_y = list(y0)
        else:
            p = r - 1
            vals_t = '=%s%d+%s' % (Lt, p, dt)
            vals_y = ['=%s%d+%s/6*(%s%d+2*%s%d+2*%s%d+%s%d)' % (Ly[j], p, dt, Lk[0][j], p, Lk[1][j], p, Lk[2][j], p, Lk[3][j], p) for j in range(m)]
        tc = '%s%d' % (Lt, r); yc = ['%s%d' % (L, r) for L in Ly]
        ks = [rhs(tc, yc)]
        y2 = ['(%s+%s/2*%s%d)' % (yc[j], dt, Lk[0][j], r) for j in range(m)]; ks.append(rhs('(%s+%s/2)' % (tc, dt), y2))
        y3 = ['(%s+%s/2*%s%d)' % (yc[j], dt, Lk[1][j], r) for j in range(m)]; ks.append(rhs('(%s+%s/2)' % (tc, dt), y3))
        y4 = ['(%s+%s*%s%d)' % (yc[j], dt, Lk[2][j], r) for j in range(m)]; ks.append(rhs('(%s+%s)' % (tc, dt), y4))
        cells = [(Lt, vals_t)] + list(zip(Ly, vals_y)) + [(Le[j], extra[j](r, tc, yc)) for j in range(ne)] + \
                [(Lk[q][j], '=' + ks[q][j]) for q in range(4) for j in range(m)]
        for L, v in cells:
            c = ws['%s%d' % (L, r)]; c.value = v; c.number_format = fmt; c.border = BOX
            c.font = fBlue if (i == 0 and (L == Lt or L in Ly) and not (isinstance(v, str))) else fN
    s.r = r0 + n + 2
    return r0, r0 + n, [Lt] + Ly
