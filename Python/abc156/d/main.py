n,a,b = map(int,input().split())
MOD = 10**9 + 7


# コンビネーション
def comb(x, y):
    ans = 1
    for i in range(y):
        ans = (ans * (x-i)) % MOD
    for i in range(1,y+1):
        ans = (ans * pow(i,MOD-2,MOD)) % MOD
    return ans

ans = pow(2,n,MOD)
ans -= comb(n,a)
ans -= comb(n,b)
ans %= MOD
print(ans-1)