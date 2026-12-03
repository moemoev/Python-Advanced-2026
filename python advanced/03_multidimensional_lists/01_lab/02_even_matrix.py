i = int(input())

matrix = []

for _ in range(i):
    matrix.append([int(el) for el in input().split(", ") if int(el) % 2 == 0])

print(matrix)