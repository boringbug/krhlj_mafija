# I need to make the float function not cut the numbers. So using float64 mby
# or something like mpmath

# Mby i can mesure the time to get a feel for how fast this version is

def parse_line(line):
    l_str = ""
    root_str = ""
    list_read = False

    roots_list = []

    for character in line:

        if character == ':':
            list_read = True
            continue

        match list_read:
            case False:
                l_str += character

            case True:
                if character == "[":
                    continue

                if character == "," or character == "]":
                    roots_list.append(float(root_str))
                    root_str = ""
                    continue

                root_str += character

    return float(l_str), roots_list



def extract_bessel_roots(file) -> dict:
    bessel_roots = {}

    for line in table:
        l, roots_list = parse_line(line)
        
        bessel_roots[l] = roots_list
    return bessel_roots


with open("bessle_roots_table.txt") as table:
    bessel_roots = extract_bessel_roots(table)

print(bessel_roots)
