dim = int(input())
matrix = [[int(el) for el in input().split(" ")] for _ in range(dim)]

if dim:
    bombs = [tuple(int(idx) for idx in el.split(",")) for el in input().split(" ")]
else:
    bombs = None

def detonate_bombe(coords: tuple[int, int]) -> None:
    x, y = coords[0], coords[1]
    val_bomb = matrix[x][y]

    if val_bomb <= 0:
        return

    for i in range(max(x - 1, 0), min(x + 2, dim)):
        for j in range(max(y - 1, 0), min(y + 2, dim)):
            if matrix[i][j] > 0:
                matrix[i][j] -= val_bomb


def get_pos_sum(n: int) -> int:
    sum_pos_vals = 0
    for i in range(n):
        sum_pos_vals += sum([el for el in matrix[i] if el > 0])

    return sum_pos_vals


def get_alive_cells(n: int) -> int:
    count_alive_cells = 0
    for i in range(n):
        count_alive_cells += len([el for el in matrix[i] if el > 0])

    return count_alive_cells


def bomb_in_field(b):
    x, y = b[0], b[1]
    if x not in range(dim) or y not in range(dim):
        return False

    return True

if bombs:
    for b in bombs:
        if not bomb_in_field(b):
            continue

        detonate_bombe(b)

print(f"Alive cells: {get_alive_cells(dim)}")
print(f"Sum: {get_pos_sum(dim)}")
for i in range(dim):
    print(*matrix[i])
