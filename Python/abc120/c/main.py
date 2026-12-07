s = list(input())

stack = []

ans = 0
for i in range(len(s)):
    stack.append(s[i])
    if len(stack) >= 2 and stack[-1] != stack[-2]:
        stack.pop()
        stack.pop()
        ans += 2
print(ans)