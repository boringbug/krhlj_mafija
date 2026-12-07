with open("bessle_roots_table.txt") as table:
    bessel_roots = {}

    for line in table:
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

            bessel_roots[float(l_str)] = roots_list




print(bessel_roots)
