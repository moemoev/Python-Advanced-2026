row, col = [int(el) for el in input().split(", ")]
matrix = [[int(el) for el in input().split(" ")]for _ in range(row)]

for j in range(col):
    nums = []
    for i in range(row):
        nums.append(matrix[i][j])

    print(sum(nums))