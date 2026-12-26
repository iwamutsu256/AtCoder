from collections import deque

n,m,y = map(int,input().split())

p = list(map(int,input().split()))

paths = [[] for _ in range(n+1)]
for i in range(m):
    u,v,c = map(int,input().split())
    paths[u].append((v,c,2*i))
    paths[v].append((u,c,2*i+1))

danger_color_set = set()
for i in range(2**8):
    str_num = str(bin(i)[2:]).zfill(8)
    price = 0
    for j in range(8):
        if str_num[7-j] == "1":
            price += p[j]
    if price > y:
        danger_color_set.add(i)


# 条件見ながらBFS
# 地点、p(2進法),距離
queue = deque([])
queue.append((1,0,0))

visited = [[False for _ in range(2**8)] for _ in range(n+1)]

while queue:
    node, price_set, dist = queue.popleft()
    # visited[node] = True
    # if path_num:
    #     visited[path_num] = True
    if node == n:
        print(dist)
        exit()
    for path in paths[node]:
        next, color, path_num = path
        next_price_set = price_set | (2**(color-1))
        if (next_price_set not in danger_color_set) and (not visited[next][next_price_set]):
            queue.append((next,next_price_set, dist+1))
            visited[next][next_price_set] = True
            # visited[path_num] = True
else:
    print(-1)
