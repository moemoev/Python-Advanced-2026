from collections import deque

food = int(input())
queue = deque(int(el) for el in input().split())

print(max(queue))

while queue:
    order = queue[0]

    if order > food:
        print(f"Orders left: {' '.join(str(el) for el in queue)}")
        break

    food -= order
    queue.popleft()

else:
    print(f"Orders complete")