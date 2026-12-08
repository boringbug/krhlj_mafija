# I need to make the float function not cut the numbers. So using float64 mby
# or something like mpmath

# Mby i can mesure the time to get a feel for how fast this version is

from mpmath import mpf, mp

mp.pretty = True
mp.dps = 50

def parse_line(line):
    l_str, _, rest = line.partition(':')
    rest = rest.strip().strip('[]')

    roots_list = [mpf(x) for x in rest.split(',')]

    return mpf(l_str), roots_list


def extract_bessel_roots(file) -> dict:
    bessel_roots = {}

    for line in file:
        l, roots_list = parse_line(line)
        
        bessel_roots[l] = roots_list
    return bessel_roots


def get_bessel_roots(file_path: str) -> dict:
    with open(file_path) as table:
        return extract_bessel_roots(table)


def main():
    bessel_roots = get_bessel_roots("bessle_roots_table.txt")
    print(bessel_roots)


if __name__ == "__main__":
    main()
