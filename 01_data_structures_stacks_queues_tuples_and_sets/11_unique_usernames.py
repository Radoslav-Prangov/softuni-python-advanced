n = int(input())

usernames = set()

for _ in range(n):
    u_name = input()
    usernames.add(u_name)

for u_name in usernames:
    print(u_name)