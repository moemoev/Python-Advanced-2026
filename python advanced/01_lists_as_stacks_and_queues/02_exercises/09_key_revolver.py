from collections import deque

price_bullet = int(input())
size_barrel = int(input())
bullets_ss = [int(el) for el in input().split(" ")]
locks = deque(int(el) for el in input().split(" "))
money = int(input())

load_barrel = min(len(bullets_ss), size_barrel)

while bullets_ss and locks:
    bullet = bullets_ss.pop()
    val_lock = locks[0]

    if bullet <= val_lock:
        print("Bang!")
        locks.popleft()
    else:
        print("Ping!")

    money -= price_bullet
    load_barrel -= 1

    if load_barrel == 0:
        if not bullets_ss:
            continue

        print("Reloading!")
        load_barrel = min(len(bullets_ss), size_barrel)

locks_left = len(locks)
bullets_left = len(bullets_ss)

if locks_left == 0:
    print(f"{bullets_left} bullets left. Earned ${money}")
else:
    print(f"Couldn't get through. Locks left: {locks_left}")