n,m = map(int,input().split())
s = [list(map(int,input().split())) for _ in range(n)]
t = [list(map(int,input().split())) for _ in range(m)]
ts = set(map(tuple,t))
# print(ts)
if m > 2*n:
    print(-1)
    exit()

s = sorted(s,key=lambda x: (x[0]+x[1],x[0]))
t = sorted(t,key=lambda x: (x[0]+x[1],x[0]))

flags = dict()
for i in range(m):
    flags[(t[i][0],t[i][1])] = False

# print(s,t)
dx,dy = [t[0][i]-s[0][i] for i in range(2)]
# print(dx,dy)

count = 0
for i in range(n):
    if (s[i][0]+dx,s[i][1]+dy) not in ts:
        print(-1)
        exit()
    if not flags[(s[i][0]+dx,s[i][1]+dy)]:
        flags[(s[i][0]+dx,s[i][1]+dy)] = True
        count += 1

dx2,dy2 = [t[-1][i]-s[-1][i] for i in range(2)]
# print(dx2,dy2)
for i in range(n):
    if (s[i][0]+dx2,s[i][1]+dy2) not in ts:
        print(-1)
        exit()
    if not flags[(s[i][0]+dx2,s[i][1]+dy2)]:
        flags[(s[i][0]+dx2,s[i][1]+dy2)] = True
        count += 1

if count == m:
    print(2)
    print(dx,dy)
    print(dx2,dy2)
else:
    print(-1)