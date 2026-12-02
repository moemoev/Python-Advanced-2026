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

    if token[0].isdigit() and token in vip:
        vip.remove(token)
    elif token in regular:
        regular.remove(token)

    token = input()

print(len(vip.symmetric_difference(regular)))

for el in sorted(vip):
    print(el)
for el in sorted(regular):
    print(el)
# print('\n'.join(sorted(vip)))     #this will make judge not pass, adds blank lines
# print('\n'.join(sorted(regular)))