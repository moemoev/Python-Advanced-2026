from collections import deque

queue = deque(input().split(" "))
n = int(input())

while len(queue) > 1:
    # for i in range(1, n):
    #     queue.rotate(-1)

    queue.rotate(-(n - 1)) # rotate left

    print(f"Removed {queue.popleft()}")

print(f"Last is {queue.popleft()}")
