n,m = map(int,input().split())

starts = []
goals = []
ways = []
ways2 = []
for i in range(n):
    s,l = map(int,input().split())
    ways.append((s,(s+l)%m))
    ways2.append((s,l))

ways.sort(key=lambda x: x[1])
ways2.sort()
print(ways,ways2)

# for way in ways:
#     pass
count = 0
start, end = ways[0]
index = 0
for i in range(1):
    while ways2[index][0] <= end:
        if ways[index][1] + (end-start) - (end-ways2[index][0]) >= m:
            count += 1
        index += 1
print(count)