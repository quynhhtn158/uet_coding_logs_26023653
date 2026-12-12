n = list(map(int,input().split()))
d = {'positives':0, 'negatives':0, 'zeros':0}
for i in n:
  if i > 0:
    d['positives'] += 1
  elif i < 0:
    d['negatives'] += 1
  elif i == 0:
    d['zeros'] += 1
print(d)
  