n = int(input())
monsters = [list(map(int,input().split())) for _ in range(n)]

target_level = monsters[-1][0]

if target_level > n:
    print(-1)
    exit()
# print(monsters, target_level)
if n == 1:
    print(monsters[-1][1])
    exit()

dp = [[10**15 for _ in range(n+1)] for _ in range(n)]
dp[0][1] = 0
if monsters[0][0] == 1:
    dp[0][2] = monsters[0][1]
for i in range(1,n):
    for j in range(1,n+1):
        if monsters[i][0] < j:
            dp[i][j] = min(dp[i-1][j-1]+monsters[i][1], dp[i-1][j])
        else:
            dp[i][j] = dp[i-1][j]


# print(dp[n-2][target_level:])

p = min(dp[n-2][target_level:])
if p == 10**15:
    print(-1)
else:
    print(p+monsters[-1][1])