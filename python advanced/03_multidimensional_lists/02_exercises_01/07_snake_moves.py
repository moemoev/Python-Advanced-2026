from collections import deque

row, col = [int(el) for el in input().split(" ")]
snake = deque(input())

matrix = []

for i in range(row):
    row = ""
    for j in range(col):
        row += snake[0]
        snake.rotate(-1)

    matrix.append(row) if i % 2 == 0 else matrix.append(row[::-1])

for row in matrix:
    print(row)