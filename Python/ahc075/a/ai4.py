import sys
from time import time

s_time = time()
N, S = map(int, input().split())
MAX_VAL = 1 << 20  # 1,048,576

# S が 2^20 以下の場合は 2の累乗定規で即座に誤差 0
if S <= MAX_VAL:
    print(max(1, S - 1))
    print(*[min(MAX_VAL, 1 << i) for i in range(N)])
    sys.exit(0)

# 1. コードテストのあなたの 2進数ベース構成（52枚）を土台にする
# [2^0 .. 2^16] * 3 (51枚, 合計 393,213) + [1] (1枚) = 52枚
# これにより、2^0..2^16 の 1 刻み定規の性質を保ちつつ、グラフの真ん中付近で S と交差できる
base = [1 << i for i in range(17)] * 3 + [1]
base.sort()  # 52枚, 合計 393,214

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

REM = N - len(base)  # 残り 8枚をビームサーチで 1枚ずつ構築して詰める

def run_beam(k, beam_width, time_limit):
    init_total = acc[k]
    if init_total >= S:
        return abs(init_total - S), base + [MAX_VAL] * REM

    beam = [(S - init_total, init_total, [], {0: 1})]
    local_best_diff = S - init_total
    local_best_cards = base + [MAX_VAL] * REM

    for step in range(REM):
        if time() - s_time > time_limit:
            break
        rem_after = REM - 1 - step
        mult_max = 1 << rem_after
        next_beam = []

        for _, cur_total, cards, state in beam:
            if cur_total >= S:
                diff = cur_total - S
                if diff < local_best_diff:
                    local_best_diff = diff
                    local_best_cards = base + cards + [MAX_VAL] * (REM - len(cards))
                continue

            need = S - cur_total

            def eval_v(v):
                if v > k:
                    return cur_total
                add = 0
                for w, cnt in state.items():
                    if w + v <= k:
                        add += cnt * acc[k - w - v]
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
            # 境界 l の前後を精密探索（最後の数枚で誤差を削り切る）
            span = 10 if step >= 5 else 3
            for d in range(-span, span + 1):
                if 1 <= l + d <= MAX_VAL:
                    cand_v.add(l + d)

            # 残り枚数があるときは増加量を分割する候補も追加
            if rem_after > 0:
                for div in (2, 3, 4, 6):
                    target_add = need // div
                    if target_add > 0:
                        l2, r2 = 1, k + 1
                        while l2 < r2:
                            m2 = (l2 + r2) // 2
                            if eval_v(m2) - cur_total <= target_add:
                                r2 = m2
                            else:
                                l2 = m2 + 1
                        if 1 <= l2 <= MAX_VAL:
                            cand_v.add(l2)

            for v in cand_v:
                nt = eval_v(v)
                diff = abs(S - nt)
                if diff < local_best_diff:
                    local_best_diff = diff
                    local_best_cards = base + cards + [v] + [MAX_VAL] * rem_after

                # 暴走防止: すでに現在の最良誤差以上にオーバーランした枝は即切り捨て
                if nt > S + local_best_diff:
                    continue

                new_state = dict(state)
                if v <= k:
                    for w, cnt in state.items():
                        nw = w + v
                        if nw <= k:
                            new_state[nw] = new_state.get(nw, 0) + cnt

                if nt <= S:
                    if nt * mult_max < S:
                        score_est = (S - nt * mult_max) * 2 + (S - nt)
                    else:
                        score_est = S - nt
                else:
                    score_est = (nt - S) * 2

                next_beam.append((score_est, nt, cards + [v], new_state))

        if not next_beam:
            break
        next_beam.sort(key=lambda x: x[0])
        seen = set()
        beam = []
        for item in next_beam:
            if item[1] not in seen:
                seen.add(item[1])
                beam.append(item)
                if len(beam) >= beam_width:
                    break

    return local_best_diff, local_best_cards

# acc[k] <= S となる最大の k を二分探索
l_k, r_k = 1, MAX_VAL
while l_k < r_k:
    m_k = (l_k + r_k + 1) // 2
    if acc[m_k] <= S:
        l_k = m_k
    else:
        r_k = m_k - 1
max_k = l_k

# acc[k] >= S >> REM となる最小の k を二分探索
l_min, r_min = 1, max_k
target_low = S >> REM
while l_min < r_min:
    m_min = (l_min + r_min) // 2
    if acc[m_min] >= target_low:
        r_min = m_min
    else:
        l_min = m_min + 1
min_k = l_min

best_diff = 10 ** 30
best_k = max_k
best_cards = base + [MAX_VAL] * REM

# min_k 〜 max_k の間を幅広く探索
samples = set([min_k, max_k])
if max_k > min_k:
    for i in range(1, 20):
        samples.add(min_k + (max_k - min_k) * i // 20)

for k_cand in sorted(samples, reverse=True):
    if time() - s_time > 1.15:
        break
    d, c = run_beam(k_cand, 24, 1.15)
    if d < best_diff:
        best_diff = d
        best_k = k_cand
        best_cards = c

# 最良 k の周辺をさらに精密探索
fine_step = max(1, (max_k - min_k) // 80)
for delta in range(-4, 5):
    k_cand = best_k + delta * fine_step
    if 1 <= k_cand <= MAX_VAL and time() - s_time < 1.85:
        d, c = run_beam(k_cand, 40, 1.85)
        if d < best_diff:
            best_diff = d
            best_k = k_cand
            best_cards = c

print(best_k)
print(*best_cards)