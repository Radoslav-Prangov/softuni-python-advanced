def neg_pos_result(*args):
    neg_sum = 0
    pos_sum = 0
    for n in args:
        if n < 0:
            neg_sum += n
        else:
            pos_sum += n
    strong, week = (("positives", "negatives")
                    if pos_sum > abs(neg_sum) else
                    ("negatives", "positives"))
    return f"{neg_sum}\n{pos_sum}\nThe {strong} are stronger than the {week}"


numbers = [int(num) for num in input().split()]

print(neg_pos_result(*numbers))