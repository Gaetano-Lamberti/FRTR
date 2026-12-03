# Case study 8.1 - batch reactor: 7 h of reaction + 1 h of dead time
from hi_data import *
Xb = brentq(lambda x: t_batch(x) - tr, 0, Xe - 1e-9)   # Goal Seek: t(X) = 7 h
nb = 24/(tr + td)                             # batches per day
nHIb = 200/0.12791/nb                         # mol HI per batch
VB = nHIb/(2*CA0*Xb)                          # nHI = 2 CA0 X V
print('X(7 h) = %.3f = %.0f%% of Xe' % (Xb, 100*Xb/Xe))
print('%d batches/day, %.0f mol HI each, V = %.1f m3' % (nb, nHIb, VB))
for x in (0.90, 0.95, 0.99):                  # cost of approaching equilibrium
    print('t for %.0f%% of Xe: %.1f h' % (100*x, t_batch(x*Xe)))
