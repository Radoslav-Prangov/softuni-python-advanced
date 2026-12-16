def even_odd_filter(**kwargs):
    temp_dictionary = {}
    for com, num in kwargs.items():
        command = com
        numbers = []
        operator = 0 if command == "even" else 1
        for n in num:
            if n % 2 == operator:
                numbers.append(n)
        temp_dictionary[command] = numbers
    sorted_dictionary = sorted(temp_dictionary.items(), key=lambda kvp: len(kvp[1]), reverse=True)
    return {k: v for k, v in sorted_dictionary}

#
# print(even_odd_filter(
#     odd=[1, 2, 3, 4, 10, 5],
#     even=[3, 4, 5, 7, 10, 2, 5, 5, 2],
# ))
#
# print(even_odd_filter(
#     odd=[2, 2, 30, 44, 10, 5],
# ))
