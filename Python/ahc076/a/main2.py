import sys
import random
n = int(input())
grid = [[[] for _ in range(n)] for _ in range(n)]

for i in range(n):
    l = list(map(int,input().split()))
    for j in range(n):
        grid[i][j].append((l[2*j],l[2*j+1]))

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

            while grid[i][j]:

                if grid[i][j] == finish_grid[i][j]:
                    if match_grid[i][j] == False:
                        match_grid[i][j] = True
                        match_count += 1
                    break

                stack = []
                # 最長のkを求める
                # None, U,D,L,R
                ks = [0 for _ in range(5)]
                flags = [True for _ in range(5)]
                present_count = len(grid[i][j])
                for k in range(present_count):
                    tg = grid[i][j][present_count-1-k]
                    if tg == (i,j) and flags[0]:
                        ks[0] += 1
                    else:
                        flags[0] = False
                    if tg[0] < i and flags[1]:
                        ks[1] += 1
                    else:
                        flags[1] = False
                    if tg[0] > i and flags[2]:
                        ks[2] += 1
                    else:
                        flags[2] = False
                    if tg[1] < j and flags[3]:
                        ks[3] += 1
                    else:
                        flags[3] = False
                    if tg[1] > j and flags[4]:
                        ks[4] += 1
                    else:
                        flags[4] = False
                    if flags == [False for _ in range(5)]:
                        break

                if ks.index(max(ks)) == 0:
                    # ランダムで空いている方にどかす
                    while True:
                        dy,dx,d = random.choice([(1,0,"D"),(-1,0,"U"),(0,1,"R"),(0,-1,"L")])
                        ny,nx = i+dy,j+dx
                        if 0 <= ny < n and 0 <= nx < n:
                            print(f"{i} {j} {max(ks)} {d}")
                            for l in range(max(ks)):
                                stack.append(grid[i][j].pop())
                            for l in range(max(ks)):
                                grid[ny][nx].append(stack.pop())
                            break
                elif ks.index(max(ks)) == 1:
                    print(f"{i} {j} {max(ks)} U")
                    for l in range(max(ks)):
                        stack.append(grid[i][j].pop())
                    for l in range(max(ks)):
                        grid[i-1][j].append(stack.pop())
                elif ks.index(max(ks)) == 2:
                    print(f"{i} {j} {max(ks)} D")
                    for l in range(max(ks)):
                        stack.append(grid[i][j].pop())
                    for l in range(max(ks)):
                        grid[i+1][j].append(stack.pop())
                elif ks.index(max(ks)) == 3:
                    print(f"{i} {j} {max(ks)} L")
                    for l in range(max(ks)):
                        stack.append(grid[i][j].pop())
                    for l in range(max(ks)):
                        grid[i][j-1].append(stack.pop())
                elif ks.index(max(ks)) == 4:
                    print(f"{i} {j} {max(ks)} R")
                    for l in range(max(ks)):
                        stack.append(grid[i][j].pop())
                    for l in range(max(ks)):
                        grid[i][j+1].append(stack.pop())

            # for k in range(present_count):
            #     if grid[i][j] == finish_grid[i][j]:
            #         if match_grid[i][j] == False:
            #             match_grid[i][j] = True
            #             match_count += 1
            #         continue
            #     present = grid[i][j].pop()

            #     # 先にx座標を合わせる
            #     if present[1] > j:
            #         print(f"{i} {j} 1 R")
            #         grid[i][j+1].append(present)
            #     elif present[1] < j:
            #         print(f"{i} {j} 1 L")
            #         grid[i][j-1].append(present)
            #     elif present[0] > i:
            #         print(f"{i} {j} 1 D")
            #         grid[i+1][j].append(present)
            #     elif present[0] < i:
            #         print(f"{i} {j} 1 U")
            #         grid[i-1][j].append(present)
            #     else:
            #         # ランダムで空いている方にどかす
            #         while True:
            #             dy,dx,d = random.choice([(1,0,"D"),(-1,0,"U"),(0,1,"R"),(0,-1,"L")])
            #             ny,nx = i+dy,j+dx
            #             if 0 <= ny < n and 0 <= nx < n:
            #                 print(f"{i} {j} 1 {d}")
            #                 grid[ny][nx].append(present)
            #                 break