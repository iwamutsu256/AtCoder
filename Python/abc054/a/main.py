a,b = map(int,input().split())

if a == 1 and b != 1:
    print("Alice")
elif a != 1 and b == 1:
    print("Bob")
elif a == 1 and b == 1:
    print("Draw")
elif a > b:
    print("Alice")
elif b > a:
    print("Bob")
else:
    print("Draw")