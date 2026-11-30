n = int(input())

vip = set()
regular = set()

for _ in range(n):
    reservation = input()

    if reservation[0].isdigit():
        vip.add(reservation)
    else:
        regular.add(reservation)

token = input()

while token != "END":

    if token[0].isdigit():
        vip.remove(token)
    else:
        regular.remove(token)

    token = input()

print(len(vip.symmetric_difference(regular)))
print('\n'.join(sorted(vip)))
print('\n'.join(sorted(regular)))