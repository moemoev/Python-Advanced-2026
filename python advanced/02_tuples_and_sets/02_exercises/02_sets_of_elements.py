n, m = [int(el) for el in input().split(" ")]
nums_1 = set()
nums_2 = set()


for _ in range(n):
    nums_1.add(int(input()))

for _ in range(m):
    nums_2.add(int(input()))

print(*nums_1.intersection(nums_2), sep='\n')