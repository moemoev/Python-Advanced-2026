row, col = [int(el) for el in input().split(" ")]

ascii_code = 97

for i in range(row):
    sym_1 = chr(i + ascii_code)
    for j in range(col):
        sym_2 = chr(i + j + ascii_code)

        print(f"{sym_1}{sym_2}{sym_1}", end=" ")

    print()
