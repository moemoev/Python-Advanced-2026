parentheses = input()

parentheses_dd = {
    '(': ')',
    '[': ']',
    '{': '}',
}
stack = []

def closes_accordingly(char: str) -> bool:
    if not stack:
        return False

    opening = stack.pop()

    if parentheses_dd[opening] != char:
        return False

    return True

for el in parentheses:
    if el in parentheses_dd.keys():
        stack.append(el)
    elif not closes_accordingly(el):
        print("NO")
        break

else:
    print("YES") if len(stack) == 0 else print("NO")