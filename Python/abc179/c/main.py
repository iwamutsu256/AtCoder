n = int(input())

count = 0
for i in range(1,n):
    j = 1
    while i*j < n:
        j += 1
        count += 1
print(count)