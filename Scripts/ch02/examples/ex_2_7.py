"""Example 2.7 - Counting the equations for a steam reformer.
From Reactions to Reactors, Chapter 2.
"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from rc_common import *

import numpy as np
from scipy.optimize import brentq

print('--- Example 2.7: counting (NC = 5, NR = 2) ->', 2, 'extent balances +', 5 - 2, 'stoichiometric relations + energy + momentum')
