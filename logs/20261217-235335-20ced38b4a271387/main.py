n = list(map(int,input().split()))
a = {}
for i in n:
  a[i] = a.get(i, 0) + 1
m = max(a.values())
for x in range(len(m)-1):
  b = min(m[x])
print(b)