n = list(map(int,input().split()))
a = {}
for i in range(len(n)-1):
  if n[i] in a:
    a[i] = a[i] + 1
  else:
    a[i] = 1
m = 0
for x in a:
  if a[x] > m:
    m = a[x]
b = []
for x in a:
  if a[x]==m:
    b.append(x)
b = min(b)
print(b)