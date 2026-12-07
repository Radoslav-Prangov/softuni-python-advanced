from collections import deque


def format_time(current_time_input: int) -> str:
    seconds_in_day = current_time_input % 86400
    hours = seconds_in_day // 3600
    minutes = (seconds_in_day % 3600) // 60
    seconds = seconds_in_day % 60
    return f"[{hours:02d}:{minutes:02d}:{seconds:02d}]"


robots_input = input().split(";")
robots = []

for item in robots_input:
    if item:
        robot_name, time = item.split("-")
        robots.append([robot_name, int(time), 0])

start_hour, start_minutes, start_seconds = map(int, input().split(":"))
current_time = start_hour * 3600 + start_minutes * 60 + start_seconds

current_command = input()
items = deque()

while current_command != "End":
    current_time += 1
    for robot in robots:
        if robot[2] <= current_time:
            print_time = format_time(current_time)
            print(f"{robot[0]} - {current_command} {print_time}")
            robot[2] = current_time + robot[1]
            break
    else:
        items.append(current_command)
    current_command = input()

while items:
    current_time += 1
    current_item = items.popleft()
    for robot in robots:
        if robot[2] <= current_time:
            print_time = format_time(current_time)
            print(f"{robot[0]} - {current_item} {print_time}")
            robot[2] = current_time + robot[1]
            break
    else:
        items.append(current_item)
