d = {}
for i in input().split():
  k,v = i.split(":",1)
  if k not in d:
    d[k] = []
  d[k].append(v)
print(d)
