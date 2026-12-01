expected_lines = int(input())
stack = []

for _ in range(expected_lines):
    cmd = input().split()
    if cmd[0] == "1":
        stack.append(int(cmd[1]))
    elif cmd[0] == "2":
        if stack:
            stack.pop()
    elif cmd[0] == "3":
        if stack:
            max_number = max(stack)
            print(max_number)
    elif cmd[0] == "4":
        if stack:
            min_number = min(stack)
            print(min_number)

print(*list(reversed(stack)), sep=", ")