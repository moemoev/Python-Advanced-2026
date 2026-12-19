from collections import deque

cups = deque(int(el) for el in input().split(" "))
bottles = [int(el) for el in input().split(" ")]

wasted_water_total = 0

while cups and bottles:
    cup_capacity = cups.popleft()
    water_filled = bottles.pop()

    cup_left_space, wasted_water = max(cup_capacity - water_filled, 0), max(water_filled - cup_capacity, 0)
    wasted_water_total += wasted_water
    if cup_left_space != 0:
        cups.appendleft(cup_left_space)

result = f"Wasted litters of water: {wasted_water_total}"

if cups:
    print(f"Cups: {' '.join(str(cup) for cup in cups)}\n" + result)
else:
    print(f"Bottles: {' '.join(str(bottle) for bottle in bottles)}\n" + result)