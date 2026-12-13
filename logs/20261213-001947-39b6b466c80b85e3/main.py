n = list(map(str,input().split()))
m = {}
for i in n:
  if i not in m:
    m[i] += 1
  else:
    m[i] = 1
print(m)
    