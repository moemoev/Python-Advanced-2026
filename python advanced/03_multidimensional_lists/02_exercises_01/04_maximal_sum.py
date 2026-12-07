import sys

row, col = [int(el) for el in input().split(" ")]
matrix = [[int(el) for el in input().split(" ")]for _ in range(row)]

dim = 3
max_sum = -sys.maxsize
idx_idy = [0,0]


def get_sum_submatrix(idx: int, idy: int, n: int) -> int:
    vals = [matrix[i][j] for j in range(idy, idy + n) for i in range(idx, idx + n)]

    return sum(vals)

def get_matrix(idx: int, idy: int, n: int) -> None:
    for i in range(idx, idx + n):
       print(" ".join([str(el) for el in matrix[i][idy:idy + n]]))

for i in range(row + 1 - dim):
    for j in range(col + 1 - dim):
        sum_vals = get_sum_submatrix(i, j, dim)

        if sum_vals > max_sum:
            max_sum = sum_vals
            idx_idy = [i, j]

print(f"Sum = {max_sum}")
get_matrix(idx_idy[0], idx_idy[1], dim)