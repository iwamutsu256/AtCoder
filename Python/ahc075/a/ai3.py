import sys
from time import time

s_time = time()
N, S = map(int, input().split())
MAX_VAL = 1 << 20  # 1,048,576

# 1. 前半 50枚を「0 〜 1,000,000 まで滑らかに増え続ける」等比数列ベースで構成
# 合計が約 950,000 になるため、水平区間(プラトー)が消え、どの S でも近くに斜面がある
base = []
for i in range(50):
    # 小さい値(1, 2, 3...)から始まり、後半は 100,000 付近まで滑らかに広がる
    val = max(1, int(2 * (1.245 ** i)))
    base.append(min(MAX_VAL, val))

# 50枚分の DP と累積和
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

# 2. 残り 10枚 (REM = 10) と上限 k を探索
# S が最大 (2^60 - 1) のときでも、残り10枚に 1 を入れれば 2^50 * 2^10 = 2^60 に到達する
REM = N - len(base)  # 10枚

# acc[k] が S / (2^REM) 以上になる最小の k を探す（ここから k を増やしていく）
min_k = 1
target_base = S >> REM
lo, hi = 1, MAX_VAL
while lo < hi:
    mid = (lo + hi) // 2
    if acc[mid] >= target_base:
        hi = mid
    else:
        lo = mid + 1
min_k = max(1, lo - 100)

best_diff = abs(acc[1] - S)
best_k = 1
best_cards = base + [MAX_VAL] * REM

# 候補となる k をいくつか試しながら、各 k に対して残り 10枚をビームサーチで決定
# まず S に最も近い k の周辺を粗く・細かくサンプリング
cand_ks = set()
# acc[k] <= S となる最大の k を基準にする
l_k, r_k = 1, MAX_VAL
while l_k < r_k:
    m_k = (l_k + r_k + 1) // 2
    if acc[m_k] <= S:
        l_k = m_k
    else:
        r_k = m_k - 1
max_k = l_k

# min_k から max_k の間を対数スケール＋線形スケールでサンプリング
step_k = max(1, (max_k - min_k) // 25)
for k_val in range(min_k, max_k + 1, step_k):
    cand_ks.add(k_val)
for d in range(-15, 16):
    if 1 <= max_k + d <= MAX_VAL:
        cand_ks.add(max_k + d)
    if 1 <= min_k + d <= MAX_VAL:
        cand_ks.add(min_k + d)

BEAM_WIDTH = 16

for k in sorted(cand_ks, reverse=True):
    if time() - s_time > 1.80:
        break

    init_total = acc[k]
    if init_total > S:
        if init_total - S < best_diff:
            best_diff = init_total - S
            best_k = k
            best_cards = base + [MAX_VAL] * REM
        continue

    beam = [(S - init_total, init_total, [], {0: 1})]

    for step in range(REM):
        if time() - s_time > 1.80:
            break
        rem_after = REM - 1 - step
        mult_max = 1 << rem_after
        next_beam = []

        for _, cur_total, cards, state in beam:
            if cur_total >= S:
                diff = cur_total - S
                if diff < best_diff:
                    best_diff = diff
                    best_k = k
                    best_cards = base + cards + [MAX_VAL] * (REM - len(cards))
                next_beam.append((diff, cur_total, cards + [MAX_VAL], state))
                continue

            def eval_v(v):
                if v > k:
                    return cur_total
                add = 0
                for s_w, cnt in state.items():
                    if s_w + v <= k:
                        add += cnt * acc[k - s_w - v]
                return cur_total + add

            # S を超えない最小の v を二分探索
            l, r = 1, k + 1
            while l < r:
                m = (l + r) // 2
                if eval_v(m) <= S:
                    r = m
                else:
                    l = m + 1

            cand_v = set()
            for d in range(-2, 3):
                if 1 <= l + d <= MAX_VAL:
                    cand_v.add(l + d)

            # 残り枚数でバランスよく近づけるための v も追加
            if rem_after > 0:
                need = (S - cur_total) // 2
                l2, r2 = 1, k + 1
                while l2 < r2:
                    m2 = (l2 + r2) // 2
                    if eval_v(m2) - cur_total <= need:
                        r2 = m2
                    else:
                        l2 = m2 + 1
                if 1 <= l2 <= MAX_VAL:
                    cand_v.add(l2)

            for v in cand_v:
                new_total = eval_v(v)
                diff = abs(S - new_total)
                if diff < best_diff:
                    best_diff = diff
                    best_k = k
                    best_cards = base + cards + [v] + [MAX_VAL] * rem_after

                if new_total > S + best_diff:
                    continue

                new_state = dict(state)
                if v <= k:
                    for s_w, cnt in state.items():
                        nw = s_w + v
                        if nw <= k:
                            new_state[nw] = new_state.get(nw, 0) + cnt

                if new_total <= S:
                    if new_total * mult_max < S:
                        score_est = (S - new_total * mult_max) + (S - new_total)
                    else:
                        score_est = S - new_total
                else:
                    score_est = (new_total - S) * 2

                next_beam.append((score_est, new_total, cards + [v], new_state))

        if not next_beam:
            break
        next_beam.sort(key=lambda x: x[0])
        seen = set()
        beam = []
        for item in next_beam:
            if item[1] not in seen:
                seen.add(item[1])
                beam.append(item)
                if len(beam) >= BEAM_WIDTH:
                    break

print(best_k)
print(*best_cards)