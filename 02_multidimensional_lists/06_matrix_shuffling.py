def valid_command(com_chk, r, c):
    if com_chk[0] == "swap" and len(com_chk) == 5:
        if 0 <= int(com_chk[1]) < r and \
                0 <= int(com_chk[3]) < r and \
                0 <= int(com_chk[2]) < c and \
                0 <= int(com_chk[4]) < c:
            return True
    else:
        return False


rows, columns = list(map(int, input().split()))
matrix = [[sym for sym in input().split()] for _ in range(rows)]
command = input()
while command != "END":
    current_command = command.split()
    if not valid_command(current_command, rows, columns):
        print("Invalid input!")
    else:
        el_1 = matrix[int(current_command[1])][int(current_command[2])]
        matrix[int(current_command[1])][int(current_command[2])] = \
            matrix[int(current_command[3])][int(current_command[4])]
        matrix[int(current_command[3])][int(current_command[4])] = el_1
        for r in matrix:
            print(*r)
    command = input()

