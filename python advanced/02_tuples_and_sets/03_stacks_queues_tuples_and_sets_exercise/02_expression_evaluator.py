from collections import deque
from operator import add, sub, mul, floordiv
from functools import reduce

queue = deque(input().split(" "))

mapper = {
    '+': add,
    '-': sub,
    '*': mul,
    '/': floordiv,
}

nums = []
result = None

while queue:
    token = queue.popleft()

    if token not in mapper:
        nums.append(int(token))
    else:
        result = reduce(mapper[token],nums)
        nums.clear()
        if not queue:
            continue

        queue.appendleft(result)

print(result)