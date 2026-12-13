from mpmath import mpf, mp

mp.pretty = True
mp.dps = 50


def parse_line(line):
    l_str, _, rest = line.partition(':')
    rest = rest.strip().strip('[]')

    roots_list = [mpf(x) for x in rest.split(',')]

    return mpf(l_str), roots_list


def get_bessel_roots(file_path: str) -> dict:
    bessel_roots = {}
    with open(file_path, mode='r') as table:
        for line in table:
            l, roots_list = parse_line(line)
            bessel_roots[l] = roots_list
    return bessel_roots


def main():
    bessel_roots = get_bessel_roots("bessle_roots_table.txt")
    print(bessel_roots)


if __name__ == "__main__":
    main()
