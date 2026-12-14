n,m = map(int,input().split())

MOD = 10**9+7
# 階乗のリスト
f = [1 for _ in range(max(n,m)+1)]
for i in range(1,max(n,m)+1):
    f[i] = (i*f[i-1])%MOD

if abs(n-m) > 1:
    print(0)
elif n == m:
    print(2*f[n]*f[m]%MOD)
else:
    print(f[n]*f[m]%MOD)