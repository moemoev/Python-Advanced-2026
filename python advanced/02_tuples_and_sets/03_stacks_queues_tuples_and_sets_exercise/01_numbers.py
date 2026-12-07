seq_1 = set(int(el) for el in input().split())
seq_2 = set(int(el) for el in input().split())

n = int(input())

for _ in range(n):
    token = input()

    if token.startswith("Check Subset"):
        if seq_1.issubset(seq_2) or seq_2.issubset(seq_1):
            print(True)
        else:
            print(False)
        continue

    cmd = " ".join(token.split(" ")[0:2])
    nums = [int(el) for el in token.split(" ")[2::]]


    if cmd == "Add First":
        for el in nums:
            seq_1.add(el)
    elif cmd == "Add Second":
        for el in nums:
            seq_2.add(el)
    elif cmd == "Remove First":
        for el in nums:
            if el in seq_1:
                seq_1.remove(el)
    elif cmd == "Remove Second":
        for el in nums:
            if el in seq_2:
                seq_2.remove(el)

print(", ".join(str(el) for el in sorted(seq_1)))
print(", ".join(str(el) for el in sorted(seq_2)))