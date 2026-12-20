n,m = map(int,input().split())

combi = set()

for i in range(m):
    a,b = map(int,input().split())
    if a > b:
        a ,b = b,a
    combi.add((a,b))
print(len(combi))