from bisect import bisect_left, bisect_right

n,q = map(int,input().split())

ls = []
rs = []

for i in range(n):
    l,r = map(int,input().split())
    ls.append(l)
    rs.append(r)

ls.sort()
rs.sort()

# print(ls,rs)

for _ in range(q):
    s,e = map(int,input().split())
    # 開始時刻lが終了時刻eより遅いものの数
    left = bisect_left(ls,e)
    # 終了時刻rが開始時刻sより早いものの数
    right = bisect_right(rs,s)
    print(n-left+right)