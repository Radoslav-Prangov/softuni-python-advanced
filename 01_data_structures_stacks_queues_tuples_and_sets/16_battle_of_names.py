rows = int(input())

odd_sum = 0
even_sum = 0

odd_numbers_set = set()
even_numbers_set = set()

for row in range(1, rows + 1):
    command = sum([ord(char) for char in input()])
    result = int(command / row)
    if result % 2 == 0:
        even_numbers_set.add(result)
        even_sum += result
    else:
        odd_numbers_set.add(result)
        odd_sum += result

if even_sum == odd_sum:
    union_values = odd_numbers_set | even_numbers_set
    print(*union_values, sep=", ")
elif odd_sum > even_sum:
    union_values = odd_numbers_set - even_numbers_set
    print(*union_values, sep=", ")
else:
    union_values = odd_numbers_set ^ even_numbers_set
    print(*union_values, sep=", ")
