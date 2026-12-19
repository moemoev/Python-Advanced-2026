text = input()

try:
    times = int(input())
except ValueError as err:
    print(f"Variable must be an integer ")
else:
    print(text * times)