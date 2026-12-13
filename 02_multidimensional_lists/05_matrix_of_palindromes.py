r, c = list(map(int, input().split()))
start = ord("a")
matrix = [[f"{chr(x)}{chr(y)}{chr(x)}" for y in range(x, x + c)] for x in range(start, start + r)]

for element in range(r):
    print(*matrix[element], sep=" ")
