s = input()
flag = True

if s[0] != "A":
    flag = False

c_count = 0
for i in range(2,len(s)-1):
    if s[i] == "C":
        c_count += 1
if c_count != 1:
    flag = False

t = s.lower()

diff_count = 0
for i in range(len(s)):
    if s[i] != t[i]:
        diff_count += 1
if diff_count != 2:
    flag = False

if flag:
    print("AC")
else:
    print("WA")