def get_even(nums: list[int]):
    return [el for el in nums if el % 2 == 0]


def get_odd(nums: list[int]):
    return [el for el in nums if el % 2 != 0]


def even_odd(*args):
    *vals, func = args
    return func_mapper[func](vals)

func_mapper = {
    "even": get_even,
    "odd": get_odd,
}
