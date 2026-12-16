# import sys

# n,m = map(int,input().split())
# if n >= m//2:
#     print(m//2)
#     sys.exit()

# count = n
# m -= 2*n
# print(n+m//4)



































n,m = map(int,input().split())

if n >= m//2:
    print(m//2)
    exit()

# cが余っている
ans = n
m -= n*2
ans += m//4
print(ans)