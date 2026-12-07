row, col = [int(el) for el in input().split(" ")]
matrix = [[el for el in input().split(" ")]for _ in range(row)]
dim = 2


def is_constant_matrix(idx: int, idy: int, n: int) -> bool:
    vals = [matrix[i][j]for j in range(idy, idy + n) for i in range(idx, idx + n)]

    return len(set(vals)) == 1

count = 0

for i in range(row + 1 - dim):
    for j in range(col + 1 - dim):
        count += is_constant_matrix(i, j, dim)

print(count)