# 動きに重複無しで
# 直接目的のマスまで移動させられるものを移動
# 出来なかったら適当なマスに移動させる

from collections import deque
import sys
import random

n,m,q = map(int,input().split())
a = [list(map(int,input().split())) for _ in range(m)]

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
            rand_num
            if a[rand_num][j] != -1 and rand_num != i:
                if rand_num < i:
                    return (2,i-rand_num,rand_num,j)
                else:
                    return (7,rand_num-i,rand_num,j)
        while True:
            rand_num = random.choice(candidate_i)
            if a[rand_num][j] != -1 and rand_num != i:
                if rand_num < i:
                    return (2,i-rand_num,rand_num,j)
                else:
                    return (7,rand_num-i,rand_num,j)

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

print(f"boxes = {boxes}",file=sys.stderr)

print(f"sorted_count = {sorted_count}/{n*q}", file=sys.stderr)

while spaces and sorted_count < n*q:
    space = spaces.popleft()
    y,x = space
    mv, count, *target = search_space(y,x,x)
    tar_y,tar_x = target
    if mv == -1:
        continue
    # ターゲットまでロボットが移動する
    print(f"space = ({y},{x})\ntarget={target}",file=sys.stderr)
    while (robots_pos[tar_x],tar_x) != (tar_y,tar_x):
        if robots_pos[tar_x] < tar_y:
            robots_time[tar_x] += 1
            robots_time_max += 1
            robots_pos[tar_x] += 1
            if robots_time_max >= 10**5:
                break
            # print(robots_time[tar_x],tar_x,"D")
            print(robots_time_max, tar_x, "D")
        else:
            robots_time[tar_x] += 1
            robots_time_max += 1
            robots_pos[tar_x] -= 1
            if robots_time_max >= 10**5:
                break
            # print(robots_time[tar_x],tar_x,"U")
            print(robots_time_max,tar_x, "U")
    if robots_time_max >= 10**5:
        break
    # 投げる
    # print(mv, file=sys.stderr)
    dir_y, dir_x = MV[9-mv]
    robots_time[tar_x] += 1
    robots_time_max += 1
    # print(robots_time[tar_x],tar_x, "S",dir_y,dir_x,count)
    if robots_time_max >= 10**5:
            break
    print(robots_time_max, tar_x, "S", dir_y, dir_x, count)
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
    print("キューが空になりました。", file=sys.stderr)
    print(f"sorted_count = {sorted_count}/{n*q}", file=sys.stderr)
    print(f"boxes: {boxes}",file=sys.stderr)