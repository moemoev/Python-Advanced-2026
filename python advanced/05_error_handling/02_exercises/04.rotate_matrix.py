from matrix_exceptions import MatrixContentError, MatrixSizeError

def rotate_matrix(matrix):
    matrix_length = len(matrix)
    rows = matrix_length


    for i in range(matrix_length):
        for j in range(i, matrix_length):
            if not matrix[i][j].isdigit():
                raise MatrixContentError("The matrix must consist of only integers")

            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    cols = sum(len(r) for r in matrix) / rows # get all col entries for every row and then divide by amount rows, only square matrix returns non float, might break on insane tiny vals due to rounding issues

    if rows != cols:
        raise MatrixSizeError("The size of the matrix is not a perfect square")

    for i in range(matrix_length):
        matrix[i].reverse()

mtrx = []

while True:
    line = input().split()

    if not line:
        break
    mtrx.append(line)

rotate_matrix(mtrx)

for row in mtrx:
    print(*row, sep=' ')