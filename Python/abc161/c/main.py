n,k = map(int,input().split())

l = n // k

print(min(abs(n-(l*k)),abs(n-((l+1)*k))))