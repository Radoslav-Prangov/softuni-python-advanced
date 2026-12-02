user_data = input()
opening_parenthesis = "([{"
balanced_parenthesis = "()[]{}"
is_balanced = True
test_stack = []

for parenthesis in range(len(user_data)):
    current = user_data[parenthesis]
    if current in opening_parenthesis:
        test_stack.append(current)
    else:
        if not test_stack:
            is_balanced = False
            break
        combination_check = test_stack.pop() + current
        if combination_check not in balanced_parenthesis:
            is_balanced = False
            break
if is_balanced:
    print("YES")
else:
    print("NO")

