def sorting_cheeses(**kwargs)-> str:
    result = ''
    for k, v in sorted(kwargs.items(), key=lambda x: (-len(x[1]), x[0])):
        result += k + '\n'
        result += "\n".join(str(el) for el in sorted(v, reverse=True))
        result += '\n'

    return result.strip()

