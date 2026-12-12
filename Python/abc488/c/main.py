n = int(input())
s = list(input())

one_count = 0
for i in range(n):
    if s[i] == "1":
        one_count += 1

diff_count = 0
# 1*one_count + 0*(n-one_count)

for i in range(one_count):
    if s[i] == "1":
        diff_count += 1

# diff_count は1の個数
ans = one_count - diff_count
# print(diff_count)
for i in range(n-one_count):
    if s[one_count + i] == "0" and s[i] == "1":
        diff_count -= 1
    elif s[i] == "0" and s[one_count + i] == "1":
        diff_count += 1
    # print(diff_count)
    ans = min(ans,one_count - diff_count)
    # print(one_count - diff_count)
    # print(diff_count)
print(ans)