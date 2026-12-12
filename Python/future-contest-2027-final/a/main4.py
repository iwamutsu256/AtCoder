# 先に動き方を決める
# 後から経路を圧縮する

from collections import deque
import sys
import random
import copy

n,m,q = map(int,input().split())
a = [list(map(int,input().split())) for _ in range(m)]
b = copy.deepcopy(a)

MV = [(0,0),(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

def search_space(i,j,k):
    """空のマスから上下左右斜め方向の種類kのマスを探す
        無かったら、同じ列の適当なマスを選ぶ
    """
    start = (i,j,0,0)
    queue = deque([start])
    while queue:
        y,x, count, mv = queue.popleft()
        if a[y][x] == k and a[y][x] != -1 and a[y][x] != x:
            return (mv, count, y,x)
        if count == 0:
            for mvc, dir in enumerate(MV):
                if mvc == 0:
                    continue
                dy,dx = dir
                ny,nx = y+dy, x+dx
                if 0 <= ny < m and 0 <= nx < n:
                    queue.append((ny,nx,count+1,mvc))
        else:
            ny,nx = y+MV[mv][0], x+MV[mv][1]
            if 0 <= ny < m and 0 <= nx < n:
                queue.append((ny,nx,count+1,mv))
    else:
        # まだ未整列のものを、次に到達できるようにする
        # とりあえず真横
        candidate_i = []
        for box_i, _ in boxes[j]:
            candidate_i.append(box_i)
        random.shuffle(candidate_i)
        for l in range(len(candidate_i)):
            rand_num = candidate_i[l]
            if a[rand_num][j] != -1 and rand_num != i:
                if rand_num < i:
                    return (2,i-rand_num,rand_num,j)
                else:
                    return (7,rand_num-i,rand_num,j)
        else:
            return (-1,-1,-1,-1)

success = False

while success == False:

    spaces = deque()

    # ロボットがtいくつまで予約されているか
    robots_time = [0 for _ in range(n)]
    robots_time_max = 0
    # ロボットの位置
    robots_pos = [0 for _ in range(n)]

    # 各ｋの箱がどこにあるか
    boxes = [set() for _ in range(n)]

    sorted_count = 0


    for i in range(m):
        for j in range(n):
            if a[i][j] == -1:
                spaces.append((i,j))
            elif a[i][j] == j:
                sorted_count += 1
            else:
                boxes[a[i][j]].add((i,j))


    actions = []

    while spaces and sorted_count < n*q:
        space = spaces.popleft()
        y,x = space
        mv, count, *target = search_space(y,x,x)
        tar_y,tar_x = target
        if mv == -1:
            continue
        # ターゲットまでロボットが移動する
        # print(f"space = ({y},{x})\ntarget={target}",file=sys.stderr)
        while (robots_pos[tar_x],tar_x) != (tar_y,tar_x):
            if robots_pos[tar_x] < tar_y:
                robots_time[tar_x] += 1
                robots_time_max += 1
                robots_pos[tar_x] += 1
                if robots_time_max >= 10**5:
                    break
                # print(robots_time[tar_x],tar_x,"D")
                # print(robots_time_max, tar_x, "D")
            else:
                robots_time[tar_x] += 1
                robots_time_max += 1
                robots_pos[tar_x] -= 1
                if robots_time_max >= 10**5:
                    break
                # print(robots_time[tar_x],tar_x,"U")
                # print(robots_time_max,tar_x, "U")
        if robots_time_max >= 10**5:
            break
        # 投げる
        dir_y, dir_x = MV[9-mv]
        robots_time[tar_x] += 1
        robots_time_max += 1
        # print(robots_time[tar_x],tar_x, "S",dir_y,dir_x,count)
        if robots_time_max >= 10**5:
                break
        # print(robots_time_max, tar_x, "S", dir_y, dir_x, count)
        actions.append((tar_y,tar_x,y,x))
        robots_time_max += count
        boxes[a[tar_y][tar_x]].discard((tar_y,tar_x))
        if x != tar_x:
            sorted_count += 1
        if a[tar_y][tar_x] != x:
            boxes[a[tar_y][tar_x]].add((y,x))
        a[y][x] = a[tar_y][tar_x]
        a[tar_y][tar_x] = -1
        spaces.append((tar_y,tar_x))
    else:
        print(f"actions = {actions}",file=sys.stderr)

    # ロボットがtいくつまで予約されているか
    robots_time = [0 for _ in range(n)]
    # ロボットの位置
    robots_pos = [0 for _ in range(n)]

    # # 予約中のマスと、ターン
    # locks = set()

    # 各マス、順番を守るために、アクションを保存
    grid_actions = [[[] for _ in range(n)] for _ in range(m)]
    for i in range(len(actions)):
        sy,sx,gy,gx = actions[i]
        grid_actions[sy][sx].append(actions[i])
        grid_actions[gy][gx].append(actions[i])

    # 各マス、未来から逆に考えたときに、前提を考える
    # むずくて無理
    wait = []

    robots_actions = [[] for _ in range(n)]

    for i in range(len(actions)):
        robots_actions[actions[i][1]].append(actions[i])

    print(robots_actions,file=sys.stderr)

    robots_action_count = [0 for _ in range(n)]

    ans = []

    wait = []
    a = b
    time = 0
    flags = [False for _ in range(n)]
    while not all(flags):
        if time > 1000:
            success = False
            break
        for t,ty,tx,c in wait:
            if time == t:
                b[ty][tx] = c
                grid_actions[ty][tx].pop(0)
        for i in range(len(robots_actions)):
            # i番目のロボットについて、行動する
            if robots_action_count[i] >= len(robots_actions[i]):
                flags[i] = True
                continue
            target_action = robots_actions[i][robots_action_count[i]]
            sy,sx,gy,gx = target_action
            k = max(abs(sy-gy),abs(sx-gx))
            dy = (gy-sy)//k
            dx = (gx-sx)//k
            # もし、目標地点に到達していたら
            if robots_pos[i] == sy:
                if b[sy][sx] != -1 and b[gy][gx] == -1 and grid_actions[sy][sx][0] == target_action and grid_actions[gy][gx][0] == target_action:
                    # print(robots_time_max, tar_x, "S", dir_y, dir_x, count)
                    ans.append(f"{time} {sx} S {dy} {dx} {k}")
                    robots_action_count[i] += 1
                    wait.append((time+k,gy,gx,b[sy][sx]))
                    b[sy][sx] = -1
                    grid_actions[sy][sx].pop(0)
                else:
                    pass

            # 目標地点に到達していなかった場合
            else:
                if robots_pos[i] < sy:
                    ans.append(f"{time} {i} D")
                    robots_pos[i] += 1
                else:
                    ans.append(f"{time} {i} U")
                    robots_pos[i] -= 1
        time += 1
        print(time, flush=True, file = sys.stderr)
    else:
        success = True


for i in ans:
    print(i)