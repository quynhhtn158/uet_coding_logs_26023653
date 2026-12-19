d1 = eval(input())
d2 = eval(input())
m = d1.copy()
for k, v in d2.items():
  m[k] = m.get(k, 0) + v
  sorted_m = dict(sorted(m.items()))
print(sorted_m)