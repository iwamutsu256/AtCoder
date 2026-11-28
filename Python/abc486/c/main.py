n,k = map(int,input().split())
s = list(input())

ans = 0

for i in range(k):
    start_index = i
    flag = False
    while i < n:
        if s[i] == "o" and not flag:
            flag = True
            ans += 1
        elif s[i] == ".":
            flag = False
        i += k
print(ans)