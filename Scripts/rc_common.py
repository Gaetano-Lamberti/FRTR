"""Shared tools for the scripts of "From Reactions to Reactors" (G. Lamberti).

Every figure, example and problem script starts with

    import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    from rc_common import *

and finds here:
  - the graphic style of the book (grayscale only: the book is printed in black and white;
    series are told apart by line style, markers, hatching and direct labels), with W, the figure width;
  - save(fig, name): writes the PNG (400 dpi) next to the calling script;
  - the numerical methods used in the book, in the same simple form as in the text:
    trapz (trapezoidal rule), euler (explicit Euler), ctr (weighted centered differences),
    fit0 (least squares through the origin), linreg (linear least squares with standard errors).
"""
import os, sys, inspect
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch, Polygon, Ellipse
from matplotlib.lines import Line2D

R = 8.314                     # J mol-1 K-1
try:
    np.set_printoptions(legacy='1.25')   # print 0.5, not np.float64(0.5)
except (TypeError, ValueError):
    pass

# ------------------------------------------------------------------ graphic style
plt.rcParams.update({
    'font.family': ['Carlito', 'Calibri', 'DejaVu Sans'], 'font.size': 9, 'mathtext.fontset': 'dejavusans',
    'axes.linewidth': 0.6, 'axes.edgecolor': '#555555', 'axes.labelcolor': '#222222',
    'xtick.color': '#555555', 'ytick.color': '#555555', 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'axes.spines.top': False, 'axes.spines.right': False, 'savefig.dpi': 400,
    'axes.grid': True, 'grid.color': '#e6e6e6', 'grid.linewidth': 0.5,
})
import logging
logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
C1, C2, C3, C4 = '#000000', '#3a3a3a', '#5a5a5a', '#7a7a7a'
FILL, FILL2 = '#ededed', '#d0d0d0'
INK, MUTED = '#222222', '#666666'
W = 4.6                       # inches, figure width used in the book


def save(fig, name, tight=True):
    """save the figure as PNG next to the script that calls this function"""
    caller = inspect.stack()[1].filename
    path = os.path.join(os.path.dirname(os.path.abspath(caller)), name)
    fig.savefig(path, bbox_inches='tight' if tight else None, pad_inches=0.03, facecolor='white')
    plt.close(fig)
    print('figure written:', name)


def arrow(ax, x0, y0, x1, y1, **kw):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=9,
                                 lw=kw.get('lw', 1.0), color=kw.get('color', INK)))


# ------------------------------------------------------------------ numerical methods of the book
def trapz(y, x):
    """trapezoidal rule (Chapter 5): integral of y dx on the given points"""
    y, x = np.asarray(y, float), np.asarray(x, float)
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))


def cumtrapz(y, x):
    """running trapezoidal integral, starting from 0"""
    y, x = np.asarray(y, float), np.asarray(x, float)
    return np.r_[0.0, np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x))]


def euler(f, y0, t):
    """explicit Euler method (Chapter 5): y' = f(t, y) on the grid t; returns y at every point"""
    y = np.zeros((len(t), np.size(y0)))
    y[0] = y0
    for k in range(len(t) - 1):
        y[k + 1] = y[k] + (t[k + 1] - t[k]) * np.asarray(f(t[k], y[k]), float)
    return y if np.size(y0) > 1 else y[:, 0]


def ctr(t, y):
    """weighted centered differences at the interior points (Chapter 4); returns (indices, dy/dt)"""
    out = []
    for i in range(1, len(t) - 1):
        hm, hp = t[i] - t[i - 1], t[i + 1] - t[i]
        bw, fw = (y[i] - y[i - 1]) / hm, (y[i + 1] - y[i]) / hp
        out.append((hp * bw + hm * fw) / (hm + hp))
    return np.arange(1, len(t) - 1), np.array(out)


def fit0(x, y):
    """least squares through the origin, y = k x; returns (k, standard error, R2)"""
    x, y = np.asarray(x, float), np.asarray(y, float)
    k = (x @ y) / (x @ x)
    res = y - k * x
    r2 = 1 - (res ** 2).sum() / ((y - y.mean()) ** 2).sum()
    se = np.sqrt((res ** 2).sum() / (len(x) - 1) / (x @ x))
    return k, se, r2


def linreg(X, y):
    """linear least squares y = X b (Chapter 4); returns (b, standard errors, R2)"""
    X, y = np.atleast_2d(np.asarray(X, float)), np.asarray(y, float)
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    res = y - X @ b
    N, p = X.shape
    s2 = (res ** 2).sum() / (N - p)
    cov = s2 * np.linalg.inv(X.T @ X)
    return b, np.sqrt(np.diag(cov)), 1 - (res ** 2).sum() / ((y - y.mean()) ** 2).sum()


def header(text):
    print('=' * len(text))
    print(text)
    print('=' * len(text))
