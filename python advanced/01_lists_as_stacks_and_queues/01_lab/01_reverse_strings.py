token = [el for el in input()]

stack = []

while token:
    stack.append(token.pop())

print(''.join(stack))