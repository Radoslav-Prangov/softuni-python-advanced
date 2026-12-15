from collections import deque

rows, columns = [int(inp) for inp in input().split()]
matrix = [["_" for c in range(columns)] for r in range(rows)]
snake = deque(input())

for r in range(rows):
    for c in range(columns):
        if r % 2 == 0:
            matrix[r][c] = snake[0]
        else:
            matrix[r][-1-c] = snake[0]
        snake.rotate(-1)

for r in matrix:
    print("".join(r))

# This is my first solution to the problem.
# rows, columns = [int(inp) for inp in input().split()]
# matrix = [["_" for c in range(columns)] for r in range(rows)]
# snake = input()
# sym_index = 0
# for r in range(rows):
#     if r % 2 == 0:
#         for c in range(columns):
#             if sym_index < len(snake):
#                 matrix[r][c] = snake[sym_index]
#                 sym_index += 1
#             else:
#                 matrix[r][c] = snake[0]
#                 sym_index = 1
#     else:
#         for c in range(columns):
#             if sym_index < len(snake):
#                 matrix[r][-1-c] = snake[sym_index]
#                 sym_index += 1
#             else:
#                 matrix[r][-1-c] = snake[0]
#                 sym_index = 1
# for r in matrix:
#     print("".join(r))
