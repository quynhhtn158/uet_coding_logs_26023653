n = list(map(str,input().split()))
m = []
a = 0
for i in n:
  if i not in m:
    m.append(i)
    a = 1
  a += 1
print(m)
    