from collections import deque

dispenser = int(input())
queue = deque()

token = input()

while token != "Start":
    queue.append(token)
    token = input()

cmd = input()

while cmd != "End":
    cmd = cmd.split(" ")

    if cmd[0] == "refill":
        amount = int(cmd[1])
        dispenser += amount
    else:
        amount = int(cmd[0])

        if dispenser >= amount:
            dispenser -= amount
            print(f"{queue.popleft()} got water")
        else:
            print(f"{queue.popleft()} must wait")

    cmd = input()

print(f"{dispenser} liters left")