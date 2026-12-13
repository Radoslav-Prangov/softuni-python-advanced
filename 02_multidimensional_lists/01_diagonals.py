rows = int(input())

matrix = [[int(element) for element in input().split(", ")] for _ in range(rows)]

primary_diagonal = [matrix[i][i] for i in range(rows)]
secondary_diagonal = [matrix[i][-i -1] for i in range(rows)]

print(f"Primary diagonal: {', '.join(str(element) for element in primary_diagonal)}. Sum: {sum(primary_diagonal)}")
print(f"Secondary diagonal: {', '.join(str(element) for element in secondary_diagonal)}. Sum: {sum(secondary_diagonal)}")

# Initial solution is commented out below.
# The active solution is based on the approach presented during the exercise.
# primary_diagonal = []
# secondary_diagonal = []
# primary_sum = 0
# secondary_sum = 0
#
# for row in range(rows):
#     current_list = input().split(", ")
#     primary_diagonal.append(current_list[row])
#     primary_sum += int(current_list[row])
#     secondary_diagonal.append(current_list[- row - 1])
#     secondary_sum += int(current_list[- row - 1])
#
# print(f"Primary diagonal: {', '.join(primary_diagonal)}. Sum: {primary_sum}")
# print(f"Secondary diagonal: {', '.join(secondary_diagonal)}. Sum: {secondary_sum}")