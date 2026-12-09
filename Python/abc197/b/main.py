h,w,x,y = map(int,input().split())

s = [list(input()) for _ in range(h)]

count = 1
pos = x-2
while pos >= 0:
    if s[pos][y-1] == "#":
        break
    count += 1
    pos -= 1
pos = x
# print(count)
while pos < h:
    if s[pos][y-1] == "#":
        break
    count += 1
    pos += 1
pos = y-2
# print(count)
while pos >= 0:
    if s[x-1][pos] == "#":
        break
    count += 1
    pos -= 1
# print(count)
pos = y
while pos < w:
    if s[x-1][pos] == "#":
        break
    count += 1
    pos += 1
print(count)