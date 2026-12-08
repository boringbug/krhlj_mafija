# I need to make the float function not cut the numbers. So using float64 mby
# or something like mpmath

# Mby i can mesure the time to get a feel for how fast this version is

def parse_line(line):
    l_str, _, rest = line.partition(':')
    rest = rest.strip().strip('[]')

    roots_list = [float(x) for x in rest.split(',')]

    return float(l_str), roots_list


def extract_bessel_roots(file) -> dict:
    bessel_roots = {}

    for line in file:
        l, roots_list = parse_line(line)
        
        bessel_roots[l] = roots_list
    return bessel_roots


with open("bessle_roots_table.txt") as table:
    bessel_roots = extract_bessel_roots(table)

print(bessel_roots)
