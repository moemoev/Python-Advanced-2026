class ValueCannotBeNegative(Exception):
    pass

n = 5
numbers = []

for _ in range(n):
        number = int(input())
        if number < 0:
            raise ValueCannotBeNegative
        numbers.append(number)

