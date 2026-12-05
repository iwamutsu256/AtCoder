a,b = map(int,input().split())
if b >= 2*a:
    print(-1)
else:
    c = 0
    count = 0
    while c < b:
        count += 1
        c += a/(2**(count-1))
    print(count)