from mpmath import mpf, mp

mp.pretty = True
mp.dps = 50


def parse_line(line):
    index_tuple, _, integral = line.partition(':')
    return eval(index_tuple), mpf(integral)


def get_ferrer_norms(file_path: str) -> dict:
    ferrer_norms_dict = {}
    with open(file_path, mode='r') as table:
        for line in table:
            index_tuple, integral = parse_line(line)
            ferrer_norms_dict[index_tuple] = integral
    return ferrer_norms_dict


def main():
    print(get_ferrer_norms("ferrers_norm_table.txt"))


if __name__ == "__main__":
    main()
