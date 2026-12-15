from collections import deque

rows, cols = [int(el) for el in input().split()]
board = [[el for el in input()] for _ in range(rows)]
cmds = deque(el for el in input())

infested_coords = set((i, j) for j in range(cols) for i in range(rows) if board[i][j] == "B" )
player_pos = next([i, j] for j in range(cols) for i in range(rows) if board[i][j] == "P")

move_mapper = {
    'U': lambda x: (x[0] - 1, x[1]),
    'D': lambda x: (x[0] + 1, x[1]),
    'L': lambda x: (x[0], x[1] - 1),
    'R': lambda x: (x[0], x[1] + 1),
}

def is_valid_pos(coords: tuple[int,int]) -> bool:
    idx, idy = coords[0], coords[1]

    if 0 <= idx < rows and 0 <= idy < cols:
        return True

    return False

def spread_infestation(inf_coords) -> set[tuple[int, int]]:
    new_infested_coords = inf_coords.copy()
    coords_candidates = []

    for coords in inf_coords:
        for move in move_mapper:
            new_bunny = move_mapper[move](coords)
            if is_valid_pos(new_bunny):
                coords_candidates.append(new_bunny)

    new_infested_coords.update(coords_candidates)


    return new_infested_coords

def update_board(b: list[list[str]], inf_coords: set[tuple[int,int]])-> None:
    for coord in inf_coords:
        i, j = coord[0], coord[1]
        b[i][j] = "B"

def print_board(b: list[list[str]]) -> str:
    return "\n".join("".join(row) for row in b)

def move_player(new: list[int], old: list[int]):
    new_i, new_j = new[0], new[1]
    old_i, old_j = old[0], old[1]

    if is_valid_pos((new_i, new_j)):
        board[new_i][new_j] = "P"

    board[old_i][old_j] = "."

while cmds:
    cmd = cmds.popleft()

    new_player_pos = move_mapper[cmd](player_pos)
    move_player(new_player_pos, player_pos)

    if not is_valid_pos(new_player_pos):
        i, j = player_pos[0], player_pos[1]
        infested_coords = spread_infestation(infested_coords)
        update_board(board, infested_coords)
        print(print_board(board))
        print(f"won: {i} {j}")
        break


    player_pos = new_player_pos

    infested_coords = spread_infestation(infested_coords)
    update_board(board, infested_coords)

    if player_pos in infested_coords:
        i, j = player_pos[0], player_pos[1]
        print(print_board(board))
        print(f"dead: {i} {j}")
        break