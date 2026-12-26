w = int(input())
s = [list(input()) for _ in range(2)]

dp = [[0 for _ in range(w+1)] for _ in range(2)]

# 上、下

for i in range(w):
    if s[0][i] == "#":
        dp[0][i+1] = max(dp[0][i],dp[1][i])
    else:
        dp[0][i+1] = max(dp[0][i],dp[1][i]+1)
    if s[1][i] == "#":
        dp[1][i+1] = max(dp[0][i],dp[1][i])
    else:
        dp[1][i+1] = max(dp[0][i]+1,dp[1][i])

print(max(dp[0][w],dp[1][w]))