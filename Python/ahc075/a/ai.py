import sys
from time import time

s_time = time()
N, S = map(int, input().split())
MAX_VAL = 1 << 20  # 1,048,576

# 58枚の合計が約 78万〜85万 に収まるように構成（2^20 以下に確実に収める）
# あなたの構成 (2^0..2^17 * 3 = 786,429) をベースに 58枚にする
base = [1 << i for i in range(18)] * 3 + [1, 2, 4, 8]  # 計58枚, 合計 = 786,444

# 58枚分の DP と累積和
dp = [0] * (MAX_VAL + 1)
dp[0] = 1
for v in base:
    for j in range(MAX_VAL, v - 1, -1):
        dp[j] += dp[j - v]

acc = [0] * (MAX_VAL + 1)
cur = 0
for j in range(MAX_VAL + 1):
    cur += dp[j]
    acc[j] = cur

# 残り2枚 (x, y) を追加したとき、合計 k 以下になる通り数は
# f(k, x, y) = acc[k] + acc[k-x] + acc[k-y] + acc[k-x-y]
# S が最大 (2^60 - 1) でも、x=1, y=1, k=786446 とすれば 2^60 通りに到達する

best_diff = abs(acc[1] - S)
best_k = 1
best_xy = (1, 1)

# S/4 <= acc[k] <= S となる k の範囲を特定
lo = 1
for j in range(1, MAX_VAL + 1):
    if acc[j] >= S // 4:
        lo = j
        break

for k in range(max(1, lo - 2000), MAX_VAL + 1):
    if time() - s_time > 1.85:
        break
    if acc[k] > S:
        diff = acc[k] - S
        if diff < best_diff:
            best_diff = diff
            best_k = k
            best_xy = (MAX_VAL, MAX_VAL)
        break

    # x = y の場合で二分探索（x が大きいほど通り数は減る）
    l, r = 1, MAX_VAL
    best_x = 1
    while l <= r:
        m = (l + r) // 2
        val = acc[k] + 2 * (acc[k - m] if k >= m else 0) + (acc[k - 2 * m] if k >= 2 * m else 0)
        diff = abs(val - S)
        if diff < best_diff:
            best_diff = diff
            best_k = k
            best_xy = (m, m)
        if val > S:
            best_x = m
            l = m + 1
        else:
            r = m - 1

    # best_x 周辺で x, y を個別に調整
    for dx in range(-10, 11):
        x = best_x + dx
        if not (1 <= x <= MAX_VAL):
            continue
        base_val = acc[k] + (acc[k - x] if k >= x else 0)
        if base_val > S:
            if base_val - S < best_diff:
                best_diff = base_val - S
                best_k = k
                best_xy = (x, MAX_VAL)
            continue
        yl, yr = 1, MAX_VAL
        while yl <= yr:
            ym = (yl + yr) // 2
            val = base_val + (acc[k - ym] if k >= ym else 0) + (acc[k - x - ym] if k >= x + ym else 0)
            diff = abs(val - S)
            if diff < best_diff:
                best_diff = diff
                best_k = k
                best_xy = (x, ym)
            if val > S:
                yl = ym + 1
            else:
                yr = ym - 1

ans_a = base + [best_xy[0], best_xy[1]]
print(best_k)
print(*ans_a)