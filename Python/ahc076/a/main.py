import sys
import random
n = int(input())
grid = [[[] for _ in range(n)] for _ in range(n)]

for i in range(n):
    l = list(map(int,input().split()))
    for j in range(n):
        grid[i][j].append((l[2*j],l[2*j+1]))

# print(grid)

match_count = 0
match_grid = [[False for _ in range(n)] for _ in range(n)]
finish_grid = [[[] for _ in range(n)] for _ in range(n)]

goal_match_count = 0

for i in range(n):
    for j in range(n):
        y,x = grid[i][j][0]
        finish_grid[y][x].append(grid[i][j][0])
        if len(finish_grid[y][x]) == 1:
            goal_match_count += 1

print(finish_grid, file=sys.stderr)
print(goal_match_count, file=sys.stderr)

while match_count < goal_match_count:
    for i in range(n):
        for j in range(n):
            present_count = len(grid[i][j])
            # print(f"i:{i},j:{j},present_count: {present_count}",file=sys.stderr)
            for k in range(present_count):
                # print(f"k:{k}",file=sys.stderr, end="")
                # print(f"grid:{grid[i][j]},finish_grid={finish_grid[i][j]}", file=sys.stderr)
                if grid[i][j] == finish_grid[i][j]:
                    if match_grid[i][j] == False:
                        match_grid[i][j] = True
                        match_count += 1
                    continue
                present = grid[i][j].pop()
                # if present == (i,j) and grid[i][j] == []:
                #     if match_grid[i][j] == False:
                #         match_grid[i][j] = True
                #         match_count += 1
                #     continue

                # 先にx座標を合わせる
                if present[1] > j:
                    print(f"{i} {j} 1 R")
                    grid[i][j+1].append(present)
                elif present[1] < j:
                    print(f"{i} {j} 1 L")
                    grid[i][j-1].append(present)
                elif present[0] > i:
                    print(f"{i} {j} 1 D")
                    grid[i+1][j].append(present)
                elif present[0] < i:
                    print(f"{i} {j} 1 U")
                    grid[i-1][j].append(present)
                else:
                    # ランダムで空いている方にどかす
                    # for dy,dx,d in [(1,0,"D"),(-1,0,"U"),(0,1,"R"),(0,-1,"L")]:
                    while True:
                        dy,dx,d = random.choice([(1,0,"D"),(-1,0,"U"),(0,1,"R"),(0,-1,"L")])
                        ny,nx = i+dy,j+dx
                        if 0 <= ny < n and 0 <= nx < n:
                            print(f"{i} {j} 1 {d}")
                            grid[ny][nx].append(present)
                            break
    # print(match_count,file=sys.stderr)
    # print(grid,file=sys.stderr)
    # break