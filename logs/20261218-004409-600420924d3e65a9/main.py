n = list(input().split())
b = len(n)
c = n[1:b:2]
d = n[:b-1:2]
d = {}
for i in range(int(b/2)):
  d[c[i]]=d[i]
print (d)
