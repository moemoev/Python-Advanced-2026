n = int(input())
cars = set()

for _ in range(n):
    direction, license_plate = input().split(", ")

    if direction == "IN":
        cars.add(license_plate)
    elif direction == "OUT":
        cars.remove(license_plate)

if cars:
    for car in cars:
        print(car)
else:
    print(f"Parking Lot is Empty") 