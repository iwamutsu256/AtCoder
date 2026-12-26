n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))

same = 0

for i in range(n):
    count = 0
    for j in range(n):
        if a[j] == b[j]:
            count += 1
    same = max(same,count)
    b = [b[-1]] + b[:-1]
    # print(b)
print(same)