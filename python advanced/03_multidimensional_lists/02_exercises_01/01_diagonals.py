dim = int(input())
matrix = [[int(el) for el in input().split(", ")] for _ in range(dim)]

def print_prim_diagonal(n: dim) -> str:
    result = "Primary diagonal: "
    vals = [matrix[i][i]for i in range(n)]

    result += (
            ", ".join(str(val) for val in vals)
               + f". Sum: {sum(vals)}"
    )

    return result


def print_sec_diagonal(n: dim) -> str:
    result = "Secondary diagonal: "
    vals = [matrix[i][n - 1 - i] for i in range(n)]

    result += (
            ", ".join(str(val) for val in vals)
            + f". Sum: {sum(vals)}"
    )

    return result

print(print_prim_diagonal(dim))
print(print_sec_diagonal(dim))