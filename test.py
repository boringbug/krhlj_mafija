with open("bessle_roots_table.txt") as table:
    bessel_roots = {}

    for line in table:
        l_str = ""
        roots_list_str = ""
        root_str = ""
        list_read = False

        for character in line:
            if character == ':':
                list_read = True
                continue

            if list_read == False:
                l_str += character

            else:
                roots_list_str += character

        roots_list = []
        for character in roots_list_str:
            if character == "[":
                continue

            if character == "," or character == "]":
                roots_list.append(float(root_str))
                root_str = ""
                continue

            root_str += character

        print(roots_list)


print(bessel_roots)
