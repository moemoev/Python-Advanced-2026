n = int(input())

matrix = [[el for el in input()] for i in range(n)]
symbol = input()

coords = tuple()

for i in range(n):
    if symbol in matrix[i]:
        coords = (i, matrix[i].index(symbol))
        print(coords)
        break
else:
    print(f"{symbol} does not occur in the matrix")