from mpmath import mp, quad, hyp2f1, gamma
from time import time
import pandas as pd

mp.dps = 3
mp.pretty = True

#L = (21/5, 27/5, 31/5, 33/5) + tuple([m/5 for m in range(37, 50, 2)])
#M = tuple([6/5*n for n in range(1, len(L))])


def ferrers_norm(l, m):
    F_squered = lambda x: (
            ((1 - x)/(1 + x))**m *
            hyp2f1(l + 1, -l, 1 + m, 0.5 - x/2)**2
            )
    return quad(F_squered, [0, 1])/gamma(1+m)**2


ferrers_norm_table = [[]]

for n in range(1, 5):
    ferrers_norm_table.append([])
    for j in range(1, 5):
        m = 6/5*n
        l = 2*j + m + 1

        ferrers_norm_table[n].append(ferrers_norm(l, m))

print(ferrers_norm_table)

print(ferrers_norm_table[2][0])

