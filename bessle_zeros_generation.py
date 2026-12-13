from mpmath import mp, besseljzero

L = (21/5, 27/5, 31/5, 33/5) + tuple([m/5 for m in range(37, 50, 2)])

mp.pretty = True
mp.dps = 50


def sferical_bessel_zero(l: float, i: int) -> float:
    return besseljzero(l+0.5, i)


bessel_roots = {}

with open("bessle_roots_table.txt", mode="w") as FILE_BESSEL_ROOTS:
    for l in L:
        print(l)
        bessel_roots[l] = []
        for i in range(1, 3):
            bessel_roots[l].append(sferical_bessel_zero(l, i))
        print(f"{l}: {bessel_roots[l]}", file=FILE_BESSEL_ROOTS)
