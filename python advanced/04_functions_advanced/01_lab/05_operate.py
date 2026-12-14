from functools import reduce

def add_args(*args):
    return reduce(lambda x, y: x + y, args)

def sub_args(*args):
    return reduce(lambda x, y: x - y, args)

def mult_args(*args):
    return reduce(lambda x, y: x * y, args)

def div_args(*args):
    return reduce(lambda x, y: x / y, args)

sign_mapper = {
    "+": add_args,
    "-": sub_args,
    "*": mult_args,
    "/": div_args,
}

def operate(sign: str, *args):
    return sign_mapper[sign](*args)

print(operate("*", 3, 4))
