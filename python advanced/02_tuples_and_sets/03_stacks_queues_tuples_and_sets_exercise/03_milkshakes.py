from collections import deque

chocolate__ss = [int(el) for el in input().split(", ")]
cups_of_milk = deque(int(el) for el in input().split(", "))

count_milkshakes = 0

while chocolate__ss and cups_of_milk:

    if not 0 < cups_of_milk[0] or not 0 < chocolate__ss[-1]:
        if not 0 < cups_of_milk[0]:
            cups_of_milk.popleft()
        if not 0 < chocolate__ss[-1]:
            chocolate__ss.pop()

        continue

    # note: the upper version checks two pairs, where as the lower version will empty one resource and terminate with
    #  the other having ingredients left, resulting in one "empty" output and the other not as where both should be empty...


    # if chocolate__ss[-1] <= 0:
    #     chocolate__ss.pop()
    #     continue
    # if cups_of_milk[0] <= 0:
    #     cups_of_milk.popleft()
    #     continue

    if chocolate__ss[-1] == cups_of_milk[0]:
        chocolate__ss.pop()
        cups_of_milk.popleft()
        count_milkshakes += 1

        if count_milkshakes == 5:
            print("Great! You made all the chocolate milkshakes needed!")
            break
    else:
        cups_of_milk.rotate(-1)
        chocolate__ss[-1] -= 5

else:
    print("Not enough milkshakes.")

print(f"Chocolate: {', '.join(str(el) for el in chocolate__ss)}") if chocolate__ss else print("Chocolate: empty")
print(f"Milk: {', '.join(str(el) for el in cups_of_milk)}") if cups_of_milk else print("Milk: empty")