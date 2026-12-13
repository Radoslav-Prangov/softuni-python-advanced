# Individual solution.
# Note: A more optimal approach (tracking top-left indices instead of copying submatrices)
# was demonstrated during the exercise.

rows, columns = list(map(int, input().split()))

matrix = [[int(number) for number in input().split()] for _ in range(rows)]

max_sum = -float("inf")
test_matrix = []
final_matrix = []

for col_num in range(columns - 2):
    for row_num in range(rows - 2):
        test_matrix = [[matrix[x][y] for y in range(col_num, col_num + 3)] for x in range(row_num, row_num + 3)]
        test_matrix_sum = sum(sum(test_matrix[z]) for z in range(len(test_matrix)))
        if test_matrix_sum > max_sum:
            max_sum = test_matrix_sum
            final_matrix = test_matrix.copy()
print(f"Sum = {max_sum}")
for row in range(3):
    print(*final_matrix[row], sep=" ")


