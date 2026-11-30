clothes_ss = [int(el) for el in input().split()]
capacity = int(input())

racks = [0]

while clothes_ss:
    if clothes_ss[-1] + racks[-1] <= capacity:
        racks[-1] += clothes_ss.pop()
    elif clothes_ss[-1] + racks[-1] > capacity:
        racks.append(clothes_ss.pop())

print(len(racks))