n,k = map(int,input().split())

def func(n):
    n = list(str(n))
    mxs = sorted(n, reverse=True)
    mns = sorted(n)
    mx = int("".join(mxs))
    mn = int("".join(mns))
    return mx-mn
a = [0 for _ in range(k+1)]
a[0] = n
for i in range(1,k+1):
    a[i] = func(a[i-1])
print(a[k])
