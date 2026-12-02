from collections import deque
petrol_pumps = int(input())

pumps_data = deque()
# pumps_data is a queue of lists containing info about each pump:
# index 0 is the amount of petrol, index 1 is the distance to the next pump.

for _ in range(petrol_pumps):
    current_data = list(map(int, input().split()))
    pumps_data.append(current_data)

first_pump_index = 0
full_circle = False

while not full_circle:
    truck_tank = 0
    for pump in range(len(pumps_data)):
        truck_tank += pumps_data[pump][0]
        truck_tank -= pumps_data[pump][1]
        if truck_tank < 0:
            break
    if truck_tank >= 0:
        full_circle = True
    else:
        first_pump_index += 1
        current_pump = pumps_data.popleft()
        pumps_data.append(current_pump)

print(first_pump_index)



