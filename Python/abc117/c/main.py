n,m = map(int,input().split())
x = list(map(int,input().split()))
x.sort()


# left = -1
# right = 2*10**5

# def check(k):
#     count = 0
#     pos = -(10**7)
#     for i in range(m):
#         if x[i] - pos > k:
#             print(x[i])
#             count += 1
#             pos = x[i]
#     if count > n:
#         return False
#     else:
#         return True

# min_int = right
# while abs(right - left) > 1:
#     mid = (left+right)//2
#     if check(mid):
#         min_int = mid
#         right = mid
#     else:
#         left = mid
# print(min_int)

if m <= n:
    print(0)
    exit()

y = []
for i in range(m-1):
    y.append(abs(x[i+1]-x[i]))
y.sort(reverse=True)
y = y[min(len(y),n-1):]
print(sum(y))