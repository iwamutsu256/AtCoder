from collections import deque

n = int(input())
a = [list(map(int,input().split())) for _ in range(n)]


moves = [(1,0),(0,1),(-1,0),(0,-1)]
queue = deque([(0,0,1)])
visited = [[False for _ in range(n)] for _ in range(n)]

while queue:
    x,y,count = queue.popleft()
    if (x,y) == (n-1,n-1):
        print(count)
        exit()
    for dx,dy in moves:
        nx,ny = x+dx,y+dy
        if nx < 0 or nx >= n or ny < 0 or ny >= n:
            continue
        if (x+y) % 2 == 0 and a[x][y] > a[nx][ny] and not visited[nx][ny]:
            queue.append((nx,ny,count+1))
            visited[nx][ny] = True
        elif (x+y) % 2 == 1 and a[x][y] < a[nx][ny] and not visited[nx][ny]:
            queue.append((nx,ny,count+1))
            visited[nx][ny] = True
else:
    print(-1)