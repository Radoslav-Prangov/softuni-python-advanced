def even_odd(*args):
    num_list = []
    operator = 0 if args[-1] == "even" else 1
    for n in args[:-1]:
        if int(n) % 2 == operator:
            num_list.append(n)
    return num_list


# print(even_odd(1, 2, 3, 4, 5, 6, "even"))
# print(even_odd(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "odd"))
