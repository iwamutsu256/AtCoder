from collections import deque

n,q = map(int,input().split())

edges = [[] for _ in range(n)]

for i in range(n-1):
    a,b = map(int,input().split())
    a -= 1
    b -= 1
    edges[a].append(b)
    edges[b].append(a)

# print(edges)
# dfs
points = [None for _ in range(n)]
# 偶数か
points[0] = True
visited = [False for _ in range(n)]
visited[0] = True
queue = deque([(0,True)])
while queue:
    node, iseven= queue.popleft()
    points[node] = iseven
    for i in edges[node]:
        if not visited[i]:
            queue.append((i,not iseven))
            visited[i] = True

# print(points)

for i in range(q):
    c,d = map(int,input().split())
    c -= 1
    d -= 1
    if points[c] != points[d]:
        print("Road")
    else:
        print("Town")