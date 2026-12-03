row, col = [int(el) for el in input().split(", ")]

matrix = [[int(el) for el in input().split(", ")] for _ in range(row)]

idx_tls = [0,0] # top-left idx of desired matrix(top left submatrix)
dim_tls = 2
max_sum_tls = 0

def calc_sum(idx : int, idy: int ,n: int) -> int:
    sum_vals = 0

    for i in range(n):
        for j in range(n):
            sum_vals += matrix[idx + i][idy + j]

    return sum_vals

def print_submatrix(idx: int, idy: int, n: int) -> None:
    for i in range(idx, idx + n):
        print(*matrix[i][idy: idy + n])


for i in range(row - dim_tls + 1):
    for j in range(col  - dim_tls + 1):
        sum_submatrix = calc_sum(i, j, dim_tls)

        if sum_submatrix > max_sum_tls:
            max_sum_tls = sum_submatrix
            idx_tls = [i, j]

print_submatrix(idx_tls[0], idx_tls[1], dim_tls)
print(max_sum_tls)