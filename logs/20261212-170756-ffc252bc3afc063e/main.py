n = map(int,input().split())
k = int(input())
m = list(n)
a = m[k:]+m[:k]
b = tuple(a)
print(b)