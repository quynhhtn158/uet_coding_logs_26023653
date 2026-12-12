d1 = {}
for i in input().split():
  k, v = i.split(":")
  d[k] = int(v)
d2 = {}
for j in input().split():
  k, v = j.split(":")
  d[k] = int(v)
m = d1.copy()
for k, v in d2.items():
  m[k] = m.get(k,0) + v
print(m)