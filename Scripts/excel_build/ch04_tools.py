"""Helpers for the kinetic-data workbooks (Chapter 4 and its problems)."""
from xl_common import *


def rng(col, r0, r1):
    return '%s%d:%s%d' % (col, r0, col, r1)


def cd(t, y, r):
    """weighted centered difference, Eq. (4.8), at row r (t, y: column letters)"""
    return ('=((({t}{n}-{t}{r})*({y}{r}-{y}{p})/({t}{r}-{t}{p}))+(({t}{r}-{t}{p})*({y}{n}-{y}{r})/({t}{n}-{t}{r})))/({t}{n}-{t}{p})'
            .format(t=t, y=y, r=r, p=r - 1, n=r + 1))


def data_table(s, labels, cols, fmt='0.000', blue=None, extra=None):
    """data columns (lists) followed by formula columns; extra[j](i, r, r0, r1) -> formula.
    Returns (r0, r1). The data columns are blue."""
    n = len(cols[0])
    funcs = [(lambda i, r, c=c: c[i]) for c in cols]
    r_first = s.r + 1
    r_last = r_first + n - 1
    for f in (extra or []):
        funcs.append(lambda i, r, f=f: f(i, r, r_first, r_last))
    r0, r1 = s.table(labels, n, funcs, fmt=fmt)
    for r in range(r0, r1 + 1):
        for j in range(len(cols)):
            s.ws.cell(r, 1 + j).font = fBlue
    return r0, r1


def origin(x, y):
    """least squares through the origin, y = b x (Eq. 4.24)"""
    return '=SUMPRODUCT(%s,%s)/SUMPRODUCT(%s,%s)' % (x, y, x, x)


def r2_origin(x, y, b):
    return '=1-SUMPRODUCT((%s-%s*%s)^2)/DEVSQ(%s)' % (y, b, x, y)


def linest(y, x, row, col, const='TRUE'):
    """element of LINEST(y, x, const, TRUE): row 1 coefficients (last x first), row 2 standard errors"""
    return '=INDEX(LINEST(%s,%s,%s,TRUE),%d,%d)' % (y, x, const, row, col)


def tq(dof):
    return '=TINV(0.05,%s)' % dof
