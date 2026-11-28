n,m = map(int,input().split())
a = set(map(int,input().split()))
for i in range(m):
    x,y = map(int,input().split())
    a.remove(x)
    a.add(y)
print(*sorted(list(a)))