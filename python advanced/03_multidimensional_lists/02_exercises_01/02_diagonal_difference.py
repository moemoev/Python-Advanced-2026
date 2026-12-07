dim = int(input())
matrix = [[int(el) for el in input().split(" ")]for _ in range(dim)]

def get_prim_diag(n: int) -> list[int]:
    vals = [matrix[i][i]for i in range(n)]

    return vals


def get_sec_diag(n: int) -> list[int]:
    vals = [matrix[n - i - 1][i] for i in range(n - 1, -1, -1)]

    return vals

sum_prim_diag = sum(get_prim_diag(dim))
sum_sec_diag = sum(get_sec_diag(dim))

print(abs(sum_prim_diag - sum_sec_diag))