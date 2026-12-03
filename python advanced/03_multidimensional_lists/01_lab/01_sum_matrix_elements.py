i, j = [int(el) for el in input().split(", ")]

matrix = []
for _ in range(i):
    matrix.append([int(el)for el in input().split(", ")])

print(sum([sum([el for el in i]) for i in matrix]))
print(matrix)