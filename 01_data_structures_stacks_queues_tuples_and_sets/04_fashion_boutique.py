clothes_stack = list(map(int, input().split()))
rack_capacity = int(input())

racks_count = 0
if clothes_stack:
    racks_count = 1

current_rack = 0

for clothes in range(len(clothes_stack)):
    current_clothe = clothes_stack.pop()
    if current_rack + current_clothe <= rack_capacity:
        current_rack += current_clothe
    else:
        racks_count += 1
        current_rack = current_clothe

print(racks_count)