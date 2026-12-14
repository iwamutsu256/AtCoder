n = int(input())
a = list(map(int,input().split()))

count = 1
bc = 0
for i in range(n):
    if a[i] == count:
        count += 1
    else:
        bc += 1
if bc == n:
    print(-1)
else:
    print(bc)