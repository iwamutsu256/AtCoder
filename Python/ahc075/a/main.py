import sys
import math

n,s = map(int,input().split())

def print_answer():
    print(k)
    print(*a)

def calc_points():
    dp = [[0 for _ in range(k+1)] for _ in range(n+1)]
    dp[0][0] = 1
    for i in range(n):
        for j in range(k+1):
            dp[i+1][j] = dp[i][j]
            if j >= a[i]:
                dp[i+1][j] += dp[i][j-a[i]]
    pattern_count = sum(dp[n])
    if s == pattern_count:
        print("points = ",math.floor(10**3 * (260 - 10 * math.log2(k))),file=sys.stderr)
    else:
        print("points = ",math.floor(10**3 * (60 - math.log2(abs(pattern_count - s) + 1))),file=sys.stderr)


k = 60
a = [1 for _ in range(n)]
print_answer()
calc_points()