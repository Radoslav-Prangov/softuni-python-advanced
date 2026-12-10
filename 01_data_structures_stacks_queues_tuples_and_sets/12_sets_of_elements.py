sets_length = list(map(int, input().split()))

set_n = set()
set_m = set()

for _ in range(sets_length[0]):
    element = input()
    set_n.add(element)

for _ in range(sets_length[1]):
    element = input()
    set_m.add(element)

final_set = set_n & set_m

for element in final_set:
    print(element)