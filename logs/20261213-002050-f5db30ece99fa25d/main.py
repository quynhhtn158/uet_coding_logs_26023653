n = input().split()
m = {}
for i in n:
  if i in m:
    m[i] += 1
  else:
    m[i] = 1
print(m)
    