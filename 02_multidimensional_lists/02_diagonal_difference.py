columns = int(input())

matrix = [[int(number) for number in input().split()] for _ in range(columns)]

primary_diagonal = [matrix[x][x] for x in range(columns)]
secondary_diagonal = [matrix[x][-x - 1] for x in range(columns)]

print(abs(sum(primary_diagonal) - sum(secondary_diagonal)))
