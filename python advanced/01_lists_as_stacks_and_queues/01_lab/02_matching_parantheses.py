token = list(input())
idx_ss= []

for i in range(len(token)):
    if token[i] == '(':
        idx_ss.append(i)
    elif token[i] == ')':
        print(''.join(token[idx_ss.pop(): i +1]))