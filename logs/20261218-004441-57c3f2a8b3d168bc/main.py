n = list(input().split())
b = len(n)
c = n[1:b:2]
m = n[:b-1:2]
d = {}
for i in range(int(b/2)):
  d[c[i]]=m[i]
print (d)
