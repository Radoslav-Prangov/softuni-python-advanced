def neg_pos_result(*args):
    neg_sum = 0
    pos_sum = 0
    for n in args[0]:
        if n < 0:
            neg_sum += n
        else:
            pos_sum += n
    stronger_list = ["positives" if pos_sum > abs(neg_sum) else "negatives",
                     "positives" if pos_sum < abs(neg_sum)  else "negatives"]
    return f"{neg_sum}\n{pos_sum}\nThe {stronger_list[0]} are stronger than the {stronger_list[1]}"


numbers = list(int(num) for num in input().split())

print(neg_pos_result(numbers))