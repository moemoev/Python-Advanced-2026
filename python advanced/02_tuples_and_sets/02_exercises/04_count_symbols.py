message = input()

symbols_dd = {}

for el in message:
    if el not in symbols_dd:
        symbols_dd[el] = 0

    symbols_dd[el] += 1


print("\n".join(f"{k}: {v} time/s" for k, v in dict(sorted(symbols_dd.items(), key=lambda x: x[0])).items()))