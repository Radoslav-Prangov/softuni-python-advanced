from collections import deque

green_light_d = int(input())
free_window_d = int(input())
cars_queue = deque()
total_cars_passed = 0

command = input()

while command != "END":
    if command == "green":
        if cars_queue:
            current_car = cars_queue.popleft()
            current_green_d = green_light_d
            current_free_window_d = free_window_d
            car_left = ""
            no_cars_in_green = False

            while current_green_d > 0:
                current_green_d -= len(current_car)
                if current_green_d <= 0:
                    car_left = current_car[len(current_car) + current_green_d:]
                else:
                    total_cars_passed += 1
                    if cars_queue:
                        current_car = cars_queue.popleft()
                    else:
                        no_cars_in_green = True
                        break

            current_free_window_d -= len(car_left)
            if current_free_window_d >= 0:
                if not no_cars_in_green:
                    total_cars_passed += 1
            else:
                print("A crash happened!")
                print(f"{current_car} was hit at {car_left[current_free_window_d]}.")
                exit()
    else:
        cars_queue.append(command)

    command = input()

print("Everyone is safe.")
print(f"{total_cars_passed} total cars passed the crossroads.")