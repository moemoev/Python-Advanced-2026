from collections import deque

def get_start_pos() -> list[int]:
    for i in range(dim):
        for j in range(dim):
            if field[i][j] == 's':

                return [i, j]

    return [-1, -1] # default value that will not be checked or ever executed, ide's linting is a pain in the ...

def calc_coords(m: str, pos: list[int]) -> list[int]:
    idx, idy = pos[0], pos[1]
    x_offset, y_offset = moves[m]
    idx += x_offset
    idy += y_offset

    return [idx, idy]

def move_valid(pos: list[int]) -> bool:
    idx, idy = pos[0],pos[1]

    if idx not in range(dim) or idy not in range(dim):
        return False

    return True

def game_over(pos: list[int]) -> bool:
    idx, idy = pos[0], pos[1]
    if field[idx][idy] == "e":
        return True

    return False


dim = int(input())
cmds = deque(input().split(" "))
field = [[el for el in input().split(" ")] for _ in range(dim)]

count_coal = sum(row.count('c') for row in field )

miners_pos = get_start_pos()

moves = {
    'up': (-1, 0),
    'down': (1, 0),
    'left': (0, -1),
    'right': (0, 1),
}

collected_coal = 0

while cmds:
    move = cmds.popleft()

    new_pos = calc_coords(move, miners_pos)

    if not move_valid(new_pos):
        continue

    miners_pos = new_pos

    if game_over(miners_pos):
        print(f"Game over! {tuple(miners_pos)}")
        exit()

    idx, idy = miners_pos[0], miners_pos[1]
    if field[idx][idy] == "c":
        field[idx][idy] = "*"
        collected_coal += 1

    if collected_coal == count_coal:
        print(f"You collected all coal! ({idx}, {idy})")
        break

else:
    remaining_coal = count_coal - collected_coal
    idx, idy = miners_pos[0], miners_pos[1]
    print(f"{remaining_coal} pieces of coal left. ({idx}, {idy})")


