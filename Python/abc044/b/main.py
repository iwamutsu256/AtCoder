from collections import defaultdict

w = list(input())
char_dict = defaultdict(int)

for i in range(len(w)):
    char_dict[w[i]] += 1

flag = True
for num in char_dict.values():
    if num % 2 != 0:
        flag = False

if flag:
    print("Yes")
else:
    print("No")