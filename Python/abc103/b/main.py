s = list(input())
t = list(input())

if len(s) != len(t):
    print("No")
    exit()

if s == t:
    print("Yes")
    exit()

for i in range(len(s)):
    s = [s[-1]] + s[:-1]
    if s == t:
        print("Yes")
        exit()
else:
    print("No")