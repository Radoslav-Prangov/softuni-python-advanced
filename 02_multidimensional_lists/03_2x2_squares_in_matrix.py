rows, columns = list(map(int, input().split()))

matrix = [input().split() for _ in range(rows)]
counter = 0

for col_sym in range(columns - 1):
    for row_sym in range(rows - 1):
        if matrix[row_sym][col_sym] == matrix[row_sym + 1][col_sym] and \
                matrix[row_sym][col_sym] == matrix[row_sym][col_sym + 1] and \
                matrix[row_sym][col_sym] == matrix[row_sym + 1][col_sym + 1]:
            counter += 1

print(counter)
