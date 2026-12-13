def main():
    with open("bessle_roots_table.txt", mode='r') as file:
        bessle_roots_table = eval(file.read())
        print(bessle_roots_table)

if __name__ == "__main__":
    main()
