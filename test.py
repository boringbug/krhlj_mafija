table = open("bessle_roots_table.txt")

bessel_roots = {}

for line in table:
    l = ""
    roots_list = ""
    list_read = False

    for character in line:
        if character == ':':
            list_read = True
            continue

        if list_read == False:
            l += character

        else:
            roots_list += character


    print(l)
    print(roots_list)
    bessel_roots[float(l)] = []

