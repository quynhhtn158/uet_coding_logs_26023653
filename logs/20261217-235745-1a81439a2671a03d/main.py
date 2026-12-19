n = list(map(int,input().split()))
a = {}
for i in n:
  a[i] = a.get(i, 0) + 1
m = max(a.values())

b = []
for x in a:
  if a[x]==m:
    b.append(x)
b = min(b)
print(b)