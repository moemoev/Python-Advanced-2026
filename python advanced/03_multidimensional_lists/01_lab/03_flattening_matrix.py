i = int(input())

matrix = [[int(el) for el in input().split(", ")] for _ in range(i)]

flattened_matrix = []
for el in matrix:
    flattened_matrix += el
print(flattened_matrix)