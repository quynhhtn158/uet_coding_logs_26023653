n = tuple(map(int,input().split()))
m = list(n)
a = []
b = []
for i in m:
  if i % 2 == 0:
    a.append(i)
  elif i % 2 == 1:
    b.append(i)
print(tuple(a))
print(tuple(b))