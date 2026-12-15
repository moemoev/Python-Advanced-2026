def parse_input(*args) -> list|None:
    nums = []

    for el in args[0]:
        nums.append(el)
        if isinstance(el, str):
            nums.pop()
            return nums

    return None

def calc_vol_cube(nums: list[int]) -> int:
    vol = 1
    for el in nums:
        vol *= el

    return vol



def fill_the_box(*args) -> str:
    vals = parse_input(args)
    volume_cube = calc_vol_cube(vals[0:3])

    occupied_space = 0
    exceeded_space = 0

    for val in vals[3::]:
        if occupied_space == volume_cube:
            exceeded_space += val
            continue

        if occupied_space + val <= volume_cube:
            occupied_space += val
        else:
            val -= (volume_cube - occupied_space)
            occupied_space = volume_cube
            exceeded_space += val


    def print_result() -> str:
        if exceeded_space:
            return f"No more free space! You have {exceeded_space} more cubes."
        else:
            return f"There is free space in the box. You could put {volume_cube - occupied_space} more cubes."

    return print_result()




print(fill_the_box(2, 8, 2, 2, 1, 7, 3, 1, 5, "Finish"))
print(fill_the_box(5, 5, 2, 40, 11, 7, 3, 1, 5, "Finish"))
print(fill_the_box(10, 10, 10, 40, "Finish", 2, 15, 30))
