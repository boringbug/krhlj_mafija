from mpmath import mp, besseljzero
from numpy import save
import time

L = (21/5, 27/5, 31/5, 33/5) + tuple([m/5 for m in range(37, 50, 2)])

mp.pretty = True
mp.dps = 50

def sferical_bessel_zero(l: float, i: int):
    return besseljzero(l+0.5, i)

bessel_roots = {}

start = time.time()

for l in L:
    bessel_roots[l] = [0]
    for i in range(1, 5):
        bessel_roots[l].append(sferical_bessel_zero(l, i))

end = time.time()

print(f"Total runtime {end - start}")
