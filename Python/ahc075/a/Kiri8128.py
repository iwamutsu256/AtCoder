from sys import stderr
from math import log, exp
from random import randrange
from time import time
sTime = time()
M = 2 ** 20
def comma(n):
    return '{:,}'.format(round(n))
def sub_calc(AA):
    X = [0] * (M + 1)
    X[0] = 1
    for a in AA:
        for i in range(a, M + 1)[::-1]:
            X[i] += X[i-a]
    
    for i in range(1, M + 1):
        X[i] += X[i-1]
    
    return X
    

N, S = map(int, input().split())
score = 0
best_diff = 10 ** 20
best_k = None
A = [int(10 * 1.1 ** i) for i in range(N - 2)]
A = [5 if i == 0 else int(10 * 1.185 ** i) for i in range(N - 2)]
X = sub_calc(A)
s = 0
T = M
while X[T] > S * 0.8:
    T -= 1
print("T =", T, file=stderr)
while time() - sTime < 1.8:

    for i in range(1, T)[::-1]:
        ns = X[T] + X[T-i] * 2 + (X[T-i*2] if T-i*2 >= 0 else 0)
        if ns > S:
            best_i = i - 1
            break
        s = ns
    k = min(max(1, best_i), T - 1)

    if abs(S - s) < best_diff:
        best_diff = abs(S - s)
        best_A = A + [k] + [k]
        best_k = T

    a, b = k, k
    while a > 1 and b < T - 2:
        if s > S:
            a, b = a, b + 1
        else:
            a, b = a - 1, b
        s = X[T] + X[T-a] + X[T-b] + (X[T-a-b] if T-a-b >= 0 else 0)
        if abs(S - s) < best_diff:
            best_diff = abs(S - s)
            best_A = A + [a] + [b]
            best_k = T
    T -= 1
print("T =", T, file=stderr)
k = best_k
A = best_A
print(k)
print(*A)

score = int(1000 * (60 - log(best_diff + 1, 2)))
print("score =", comma(score), file=stderr)
print("diff =", comma(best_diff), file=stderr)

