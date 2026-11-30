nums = tuple(float(el) for el in input().split(" "))
key = []

for el in nums:
    if el not in key:
        key.append(el)
        print(f"{el:.1f} - {nums.count(el)} times")


