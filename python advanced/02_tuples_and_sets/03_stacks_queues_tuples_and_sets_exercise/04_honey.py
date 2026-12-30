from collections import deque

working_bees = deque(int(el) for el in input().split())
nectar_ss = [int(el) for el in input().split()]
process = deque(input().split())

total_honey = 0

process_mapper = {
    '+': lambda x, y: abs(x + y),
    '-': (lambda x, y: abs(x - y)),
    '*': (lambda x, y: abs(x * y)),
    '/': (lambda x, y: abs(x / y)),
}

while working_bees and nectar_ss:

    if working_bees[0] <= nectar_ss[-1]:
        bee, nectar, operator = working_bees.popleft(), nectar_ss.pop(), process.popleft()

        if operator == '/' and nectar == 0:
            continue

        total_honey += process_mapper[operator](bee, nectar)

    else:
        nectar_ss.pop()
        continue

print(f"Total honey made: {total_honey}")

if working_bees:
    print(f"Bees left: {', '.join(str(el) for el in working_bees)}")
if nectar_ss:
    print(f"Nectar left: {', '.join(str(el) for el in nectar_ss)}")