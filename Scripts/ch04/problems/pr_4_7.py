"""Problem 4.7.

A reactant decomposes by two parallel first-order reactions, A → R and A → S. Its half-life is 10
min, and the ratio CR/CS is equal to 3 throughout the experiment (no R or S at the start). Determine
k1 and k2.

From Reactions to Reactors, Chapter 4; the solution is in Appendix A4.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *
from scipy import stats
import json

s = np.log(2) / 10            # k1 + k2 from the half-life
print('k1 = %.4f, k2 = %.4f 1/min' % (0.75 * s, 0.25 * s))
