n = int(input())

max_len =0
max_intersect = []

for _ in range(n):
    first_range, second_range = input().split("-")
    first_start, first_end = [int(el) for el in first_range.split(",")]
    second_start, second_end = [int(el) for el in second_range.split(",")]

    set_1 = set(range(first_start, first_end + 1))
    set_2 = set(range(second_start, second_end + 1))

    intersect = set_1.intersection(set_2)
    length_intersect = len(intersect)

    if length_intersect > max_len:
        max_len = length_intersect
        max_intersect = list(intersect)



print(f"Longest intersection is {max_intersect} with length {max_len}")
