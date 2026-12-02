n = int(input())

even = set()
odd = set()

for i in range(1, n + 1):
    name = input()
    val = sum([ord(el) for el in name]) // i

    even.add(val) if val % 2 == 0 else odd.add(val)

sum_even = sum(even)
sum_odd = sum(odd)

if sum_even == sum_odd:
    print(*odd.union(even), sep=", ")
elif sum_even < sum_odd:
    print(*odd.difference(even), sep=", ")
elif sum_even > sum_odd:
    print(*odd.symmetric_difference(even), sep=", ")