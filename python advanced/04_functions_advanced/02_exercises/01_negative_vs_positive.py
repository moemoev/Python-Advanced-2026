def neg_vs_pos(*args):

    def get_pos():
        vals = [el for el in args if el > 0]
        return sum(vals)

    def get_neg():
        vals = [el for el in args if el < 0]
        return sum(vals)

    val_pos = get_pos()
    val_neg = get_neg()

    if abs(val_neg) < val_pos:
        message = f"The positives are stronger than the negatives"
    else:
        message = f"The negatives are stronger than the positives"

    return f"{val_neg}\n{val_pos}\n{message}"


print(neg_vs_pos(*[int(el) for el in input().split()]))