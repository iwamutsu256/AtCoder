n = int(input())
a = list(map(int,input().split()))

a.sort()
b = []
if n % 2 == 0:
    num = 1
    for i in range(n//2):
        b.append(num)
        b.append(num)
        num += 2
else:
    b.append(0)
    num = 2
    for i in range(n//2):
        b.append(num)
        b.append(num)
        num += 2

if a != b:
    print(0)
else:
    if len(b) % 2 == 0:
        print(pow(2,len(b) // 2,10**9+7))
    else:
        print(pow(2,(len(b)-1)//2,10**9+7))
