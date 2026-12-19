d1 = eval(input())
d2 = eval(input())
for k, v in d2.items():
  if k in d1:
    d1[k]+=v
  else:
    d1[k]=v
  print(dict(sorted(d1.items())))