"""Problem 4.6.

For the first-order reactions in series A → R → S, starting from pure A, derive the time at which CR
is maximum, and the maximum value. In an experiment the maximum, CR,max=0.50 CA0, is observed at 5.0
min: determine k1 and k2.

From Reactions to Reactors, Chapter 4; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy import stats
import json

k1 = np.log(4) / 5
print('k1 = %.4f 1/min, k2 = k1/2 = %.4f 1/min' % (k1, k1 / 2))
