row, col = [int(el) for el in input().split(" ")]
matrix = [[el for el in input().split(" ")]for _ in range(row)]

token = input()

def vals_valid(vals: list[int]) -> bool:
    if len(vals) != 4:
        return False

    idx_1, idy_1, idx_2, idy_2 = vals

    if idx_1 not in range(row) or idx_2 not in range(row):
        return False

    if idy_1 not in range(col) or idy_2 not in range(col):
        return False

    return True

def swap(m: list[list], vals: list[int]) -> None:
    idx_1, idy_1, idx_2, idy_2 = vals

    m[idx_1][idy_1], m[idx_2][idy_2] = m[idx_2][idy_2], m[idx_1][idy_1]

def print_matrix(m: list[list]) -> None:
    for i in range(row):
        print(" ".join(el for el in m[i]))

while token != "END":
    cmd = token.split(" ")
    try:
        idx = [int(el) for el in cmd[1:]]
    except Exception as e:
        print("Invalid input!")
        token = input()
        continue

    if not cmd[0].startswith("swap") or not vals_valid(idx):
        print("Invalid input!")
    else:
        swap(matrix, idx)
        print_matrix(matrix)

    token = input()