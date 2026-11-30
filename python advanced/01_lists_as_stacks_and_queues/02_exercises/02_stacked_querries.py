n = int(input())
stack = []

for _ in range(n):
    query = input()

    if query.startswith('1'):
        stack.append(int(query.split(" ")[1]))
    elif query.startswith('2'):
        if stack:
            stack.pop()
    elif query.startswith('3'):
        if stack:
            print(max(stack))
    elif query.startswith('4'):
        if stack:
            print(min(stack))

print(*stack[::-1], sep=", ")