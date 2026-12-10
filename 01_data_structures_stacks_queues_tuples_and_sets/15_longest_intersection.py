lines = int(input())

longest_intersection = []
max_length = 0

for command in range(lines):
    first_set = set()
    second_set = set()
    first_all, second_all = input().split("-")
    first_start, first_end = first_all.split(",")
    second_start, second_end = second_all.split(",")
    for num in range(int(first_start), int(first_end) +1):
        first_set.add(num)
    for num in range(int(second_start), int(second_end) +1):
        second_set.add(num)
    current_intersection = first_set & second_set
    if len(current_intersection) > max_length:
        max_length = len(current_intersection)
        longest_intersection = current_intersection

print(f"Longest intersection is {sorted(longest_intersection)} with length {max_length}")
