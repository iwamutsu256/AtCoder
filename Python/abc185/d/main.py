# import sys
# n,m = map(int,input().split())
# if m == 0:
#     print(1)
#     sys.exit()
# a = list(map(int,input().split()))

# a = sorted(a)
# b = []
# s = 0
# for i in range(m):
#     # print(a[i] - s - 1)
#     if a[i] - s - 1 > 0:
#         b.append(a[i]-s-1)
#     s = a[i]
# if n - s > 0:
#     b.append(n-s)

# # print(b)
# if b == []:
#     small = 0
# else:
#     small = min(b)

# ans = 0
# for i in range(len(b)):
#     if b[i] % small == 0:
#         ans += b[i]//small
#     else:
#         ans += b[i]//small + 1
# print(ans)





































from math import ceil

n,m = map(int,input().split())
a = [0] + sorted(list(map(int,input().split()))) + [n+1]

min_haba = n
for i in range(1,m+2):
    if a[i]-a[i-1]-1 != 0:
        min_haba = min(min_haba,a[i]-a[i-1]-1)

# print("min_haba",min_haba)

count = 0
for i in range(1,m+2):
    if a[i]-a[i-1]-1 != 0:
        count += ceil((a[i] - a[i-1]-1)/min_haba)
print(count)
