from collections import Counter
n = int(input())
a = list(map(int,input().split()))

dp = [[0 for _ in range(n)] for _ in range(20)]

for i in range(n):
    dp[0][i] = a[i] - 1

for i in range(1,20):
    for j in range(n):
        dp[i][j] = dp[i-1][dp[i-1][j]]

print(len(set(dp[19])))

# print(dp[19])
