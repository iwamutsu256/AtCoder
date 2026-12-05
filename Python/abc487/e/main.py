a,b,k = map(int,input().split())

if a % 2 == 0:
    print(-1)

first = 0
for i in range(100):
    print(pow(10,i,a),pow(10,i,b))
else:
    print(-1)
print(10**first-1)