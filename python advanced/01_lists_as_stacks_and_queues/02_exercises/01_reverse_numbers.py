nums = [el for el in input().split(" ")]

stack = []

while nums:
    stack.append(nums.pop())

print(*stack)

