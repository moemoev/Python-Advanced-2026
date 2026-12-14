def multiply(*ans) -> int:
    result = 1

    for el in ans:
        result *= el

    return result