import sys

sys.setrecursionlimit(10000)

n,m = map(int,input().split())

time = 100*(n-m) + 1900*m
kakuritsu = 1/(2**m)
yo = 1-kakuritsu

def x(i):
    if i > 10000:
        return 0
    return i*kakuritsu * time + yo*x(i+1)

print(round(x(1)))