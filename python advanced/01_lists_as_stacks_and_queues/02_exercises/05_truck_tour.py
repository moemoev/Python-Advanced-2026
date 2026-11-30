from collections import deque

def circle_valid() -> bool:
    sum_petrol = 0
    sum_distance = 0

    for i in range(n_pumps):
        sum_petrol += petrol_qq[i]
        sum_distance += distance_qq[i]

        if sum_petrol < sum_distance:
            return False

    else:
        return True


n_pumps = int(input())
petrol_qq = deque()
distance_qq = deque()

for _ in range(n_pumps):
    petrol, distance = [int(el) for el in input().split(" ")]
    petrol_qq.append(petrol)
    distance_qq.append(distance)

for idx in range(n_pumps):
    if circle_valid():
        print(idx)
        break

    petrol_qq.rotate(-1)
    distance_qq.rotate(-1)