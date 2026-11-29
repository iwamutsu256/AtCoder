import sys
import math
import itertools

def acc(l):
    return list(itertools.accumulate(l))

n,s = map(int,input().split())

def print_answer():
    print(k)
    print(*a)

def calc_dp(k):
    dp[0][0] = 1
    for i in range(n):
        for j in range(k+1):
            dp[i+1][j] = dp[i][j]
            if j >= a[i]:
                dp[i+1][j] += dp[i][j-a[i]]

def calc_points():
    pattern_count = sum(dp[n][:k+1])
    if s == pattern_count:
        print("points = ",math.floor(10**3 * (260 - 10 * math.log2(k))),file=sys.stderr)
    else:
        print("points = ",math.floor(10**3 * (60 - math.log2(abs(pattern_count - s) + 1))),file=sys.stderr)


a = [0 for _ in range(n//3)]
a[0] = 1
a[1] = 1
for i in range(2,(n//3)):
    a[i] = a[i-1] + a[i-2]
a = a+a+a
# print(a)

k = sum(a)
dp = [[0 for _ in range(k+1)] for _ in range(n+1)]
calc_dp(sum(a))
acc_dp = acc(dp[n])
k = 0
min_dif = s
for i in range(sum(a)):
    if min_dif > abs(acc_dp[i] - s):
        k = i
        min_dif = abs(acc_dp[i] - s)
    
print_answer()
calc_points()