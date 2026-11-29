import sys
from time import time

s_time = time()
N, S = map(int, input().split())
MAX_VAL = 1 << 20  # 1,048,576

# 1. 前半 46枚を固定（2の累乗を散らしつつ合計を 2^20 より十分小さく抑える）
# 2^0..2^15 を 2セット(32枚) + 2^0..2^13 (14枚) = 46枚, 合計 = 147,453
base = [1 << i for i in range(16)] * 2 + [1 << i for i in range(14)]
base.sort()

# 上限 k を S の大きさに応じて決定（1 <= k <= 2^20）
# S が最大 (2^60-1) でも k = 2^20 あれば余裕で到達する
k = MAX_VAL

# 前半 46枚の累積和 acc[x] = 合計が x 以下になる通り数
dp = [0] * (k + 1)
dp[0] = 1
for v in base:
    for j in range(k, v - 1, -1):
        dp[j] += dp[j - v]

acc = [0] * (k + 1)
cur = 0
for j in range(k + 1):
    cur += dp[j]
    acc[j] = cur

# もし acc[k] だけで S を超えている場合は、acc[k] <= S となる最大の k に下げる
if acc[k] > S:
    lo, hi = 1, k
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if acc[mid] <= S:
            lo = mid
        else:
            hi = mid - 1
    k = lo

# 2. 残り 14枚 (REM = 14) をビームサーチで 1枚ずつ決定
REM = N - len(base)  # 14枚
BEAM_WIDTH = 40      # 実行時間 (2.0秒) に収まるビーム幅

# ビームの各要素: (誤差評価値, 現在の総通り数, 追加したカードリスト, 状態辞書 {重み合計: 通り数})
init_total = acc[k]
beam = [(abs(S - init_total), init_total, [], {0: 1})]

best_diff = abs(S - init_total)
best_cards = base + [MAX_VAL] * REM

for step in range(REM):
    if time() - s_time > 1.75:
        # 時間切れなら残りを MAX_VAL (選ばれない値) で埋めて終了
        _, _, cards, _ = beam[0]
        best_cards = base + cards + [MAX_VAL] * (REM - len(cards))
        break

    rem_after = REM - 1 - step
    mult_max = 1 << rem_after  # 残り枚数を全部 1 にしたときの最大倍率
    next_beam = []

    for _, cur_total, cards, state in beam:
        # すでに S に到達していたら、これ以上増やさない (MAX_VAL を入れる)
        if cur_total >= S:
            diff = cur_total - S
            if diff < best_diff:
                best_diff = diff
                best_cards = base + cards + [MAX_VAL] * (REM - len(cards))
            next_beam.append((diff, cur_total, cards + [MAX_VAL], state))
            continue

        # 目標の増加量 need_add を作るためのカード値 v を二分探索で見つける
        # v を 1枚追加したときの総通り数を計算するヘルパー
        def eval_v(v):
            if v > k:
                return cur_total
            add = 0
            for s_w, cnt in state.items():
                if s_w + v <= k:
                    add += cnt * acc[k - s_w - v]
            return cur_total + add

        # S を超えない最大の v (つまり通り数が S 以下になる最小の v) を二分探索
        lo, hi = 1, k + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if eval_v(mid) <= S:
                hi = mid
            else:
                lo = mid + 1

        # 候補となる v をいくつか生成（境界 lo の周辺 + 残り枚数で割った目安値）
        cand_v = set()
        for d in range(-3, 4):
            if 1 <= lo + d <= MAX_VAL:
                cand_v.add(lo + d)
        # 残り枚数で均等に近づけるための少し大きめの v も候補に入れる
        if rem_after > 0:
            target_step = (S - cur_total) // (1 << min(rem_after, 10))
            if target_step > 0:
                l2, r2 = 1, k + 1
                while l2 < r2:
                    m2 = (l2 + r2) // 2
                    if eval_v(m2) - cur_total <= target_step:
                        r2 = m2
                    else:
                        l2 = m2 + 1
                for d in range(-2, 3):
                    if 1 <= l2 + d <= MAX_VAL:
                        cand_v.add(l2 + d)

        for v in cand_v:
            new_total = eval_v(v)
            diff = abs(S - new_total)
            if diff < best_diff:
                best_diff = diff
                best_cards = base + cards + [v] + [MAX_VAL] * rem_after

            # S を大きく超えすぎた状態は枝刈り
            if new_total > S + best_diff:
                continue

            # 状態の更新（同じ合計値はマージして状態爆発を防ぐ）
            new_state = dict(state)
            if v <= k:
                for s_w, cnt in state.items():
                    nw = s_w + v
                    if nw <= k:
                        new_state[nw] = new_state.get(nw, 0) + cnt

            # 評価関数: 残り枚数で到達可能かどうかも考慮
            if new_total <= S:
                # 残り rem_after 枚で最大 mult_max 倍まで増やせる
                max_reachable = new_total * mult_max
                if max_reachable < S:
                    # 届かない場合は不足分をペナルティにする
                    score_est = (S - max_reachable) + (S - new_total)
                else:
                    score_est = S - new_total
            else:
                score_est = (new_total - S) * 2

            next_beam.append((score_est, new_total, cards + [v], new_state))

    if not next_beam:
        break

    # 評価値が良い順にソートし、同じ new_total の重複を除いて上位 BEAM_WIDTH 個を残す
    next_beam.sort(key=lambda x: x[0])
    seen_totals = set()
    beam = []
    for item in next_beam:
        if item[1] not in seen_totals:
            seen_totals.add(item[1])
            beam.append(item)
            if len(beam) >= BEAM_WIDTH:
                break

print(k)
print(*best_cards)