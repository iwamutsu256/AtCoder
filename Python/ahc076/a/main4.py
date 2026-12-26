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

turn = 0
while match_count < goal_match_count:
    for check in range(2):
        for i in range(n):
            for jj in range(n//2):
                if check == i%2:
                    j = 2*jj+1
                else:
                    j = 2*jj
                # print(f"i,j = {(i,j)}", file=sys.stderr)
                present_count = len(grid[i][j])

                while grid[i][j]:

                    if grid[i][j] == finish_grid[i][j]:
                        if match_grid[i][j] == False:
                            match_grid[i][j] = True
                            match_count += 1
                        break

                    stack = []
                    # 周囲4マスを含めた、移動後の最長のkを求める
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

                    dists = [0 for _ in range(4)]
                    flags2 = [True for _ in range(4)]
                    for dy,dx,d in [(-1,0,0),(1,0,1),(0,-1,2),(0,1,3)]:
                        ny,nx = i+dy, j+dx
                        if 0 <= ny < n and 0 <= nx < n:
                            present_count = len(grid[ny][nx])
                            for k in range(present_count):
                                tg2 = grid[ny][nx][present_count-1-k]
                                if flags2[d] and d == 0 and tg2[0] < ny:
                                    dists[d] += 1
                                if flags2[d] and d == 1 and tg2[0] > ny:
                                    dists[d] += 1
                                if flags2[d] and d == 2 and tg2[1] < nx:
                                    dists[d] += 1
                                if flags2[d] and d == 3 and tg2[1] > nx:
                                    dists[d] += 1
                                if flags[d] == False:
                                    break
                                # if tg2 == (ny,nx) and flags2[d][0]:
                                #     dists[d][0] += 1
                                # else:
                                #     flags2[d][0] = False
                                # if tg2[0] < ny and flags2[d][1]:
                                #     dists[d][1] += 1
                                # else:
                                #     flags2[d][1] = False
                                # if tg2[0] > ny and flags2[d][2]:
                                #     dists[d][2] += 1
                                # else:
                                #     flags2[d][2] = False
                                # if tg2[1] < nx and flags2[d][3]:
                                #     dists[d][3] += 1
                                # else:
                                #     flags2[d][3] = False
                                # if tg2[1] > nx and flags2[d][4]:
                                #     dists[d][4] += 1
                                # else:
                                #     flags2[d][4] = False
                                # if flags2[d] == [False for _ in range(5)]:
                                #     break
                    # ls = []
                    l_max = 0
                    direct = -1
                    # for m in range(4):
                    #     for o in range(1,5):
                    #         if ks[o] + dists[m][o] > l_max:
                    #             direct = m+1
                    #             l_max = ks[o] + dists[m][o]
                    #         # ls.append(ks[o] + dists[m][o])

                    for dire, (kss, dist) in enumerate(zip(ks[1:],dists)):
                        if l_max < kss + dist:
                            direct = dire + 1
                            l_max = kss + dist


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
                    # elif ks.index(max(ks)) == 1:
                    elif direct == 1:
                        print(f"{i} {j} {max(ks)} U")
                        for l in range(max(ks)):
                            stack.append(grid[i][j].pop())
                        for l in range(max(ks)):
                            grid[i-1][j].append(stack.pop())
                    # elif ks.index(max(ks)) == 2:
                    elif direct == 2:
                        print(f"{i} {j} {max(ks)} D")
                        for l in range(max(ks)):
                            stack.append(grid[i][j].pop())
                        for l in range(max(ks)):
                            if not (0 <= i+1 < n):
                                print(i+1,file=sys.stderr)
                            grid[i+1][j].append(stack.pop())
                    # elif ks.index(max(ks)) == 3:
                    elif direct == 3:
                        print(f"{i} {j} {max(ks)} L")
                        for l in range(max(ks)):
                            stack.append(grid[i][j].pop())
                        for l in range(max(ks)):
                            grid[i][j-1].append(stack.pop())
                    # elif ks.index(max(ks)) == 4:
                    elif direct == 4:
                        print(f"{i} {j} {max(ks)} R")
                        for l in range(max(ks)):
                            stack.append(grid[i][j].pop())
                        for l in range(max(ks)):
                            grid[i][j+1].append(stack.pop())
                    turn += 1
print(f"turn : {turn}", file=sys.stderr)
