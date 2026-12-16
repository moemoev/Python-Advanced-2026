from collections import deque

green_phase , window = int(input()), int(input())
total_time = green_phase + window
token = input()
total_cars_passed = 0
cars = deque()

while token != "END":


    if token != "green":
        cars.append(token)
    else:
        time_passed = 0

        while time_passed < green_phase and cars:
            car = cars.popleft()
            time_left = total_time - time_passed
            time_needed = len(car)

            if time_left  >= time_needed:
                time_passed += len(car)
                total_cars_passed += 1
            else:
                print(f"A crash happened!")
                print(f"{car} was hit at {car[time_left]}.")
                exit()

    token = input()

print(f"Everyone is safe.")
print(f"{total_cars_passed} total cars passed the crossroads.")