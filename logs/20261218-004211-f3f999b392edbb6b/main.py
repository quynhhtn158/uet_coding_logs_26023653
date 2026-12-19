n = list(input().split())
b = len(n)
c = a[1:b:2]
d = a[:b-1:2]
d = {}
for i in range(0,len(n),2):
  d[c[i]] = d[i]
print (d)
