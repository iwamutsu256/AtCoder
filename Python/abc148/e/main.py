# import sys
# n = int(input())

# if n % 2 == 1:
#     print(0)
#     sys.exit()

# ans = 0

# n //= 10
# ans += n

# while n > 0:
#     n //= 5
#     ans += n
# print(ans)




































n = int(input())
if n % 2 != 0:
    print(0)
    exit()

ans = 0
n //= 2
while n > 0:
    ans += n//5
    n //= 5
print(ans)