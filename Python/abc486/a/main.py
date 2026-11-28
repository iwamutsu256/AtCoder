n = int(input())
s = list(input())
t = []
for i in range(n):
    if s[i] == "A":
        t.append("Alpha")
    elif s[i] == "B":
        t.append("Bravo")
    else:
        t.append("Charlie")
print(*t)