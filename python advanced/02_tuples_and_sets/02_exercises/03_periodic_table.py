n = int(input())

chems = set()
for _ in range(n):
    key = set(input().split())
    for el in key:
        chems.add(el)


print("\n".join(el for el in chems))