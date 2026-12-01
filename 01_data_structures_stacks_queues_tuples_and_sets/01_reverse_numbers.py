stack_numbers = list(map(int, input().split()))

print(*list(reversed(stack_numbers)), sep=" ")
