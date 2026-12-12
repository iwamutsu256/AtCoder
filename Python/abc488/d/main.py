from collections import Counter

n = int(input())
p = list(map(int,input().split()))


dp = [[0 for _ in range(n)] for _ in range(20)]

for i in range(n):
    dp[0][i] = p[i] - 1

for i in range(1,20):
    for j in range(n):
        dp[i][j] = dp[i-1][dp[i-1][j]]

# print(dp[19])
counter = Counter(dp[19])
ans = 0
for i in counter.values():
    ans += i*(i-1)//2
print(ans)