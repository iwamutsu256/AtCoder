def md(x):
    ans = 0
    for i in range(len(x)):
        ans += abs(x[i])
    return ans

def ud(x):
    ans = 0
    for i in range(len(x)):
        ans += x[i] ** 2
    return ans ** 0.5

def cd(x):
    ans = 0
    for i in range(len(x)):
        ans = max(abs(x[i]),ans)
    return ans

n = int(input())
x = list(map(int,input().split()))

print(md(x))
print(ud(x))
print(cd(x))