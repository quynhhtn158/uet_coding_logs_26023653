n = list(map(int,input().split()))
m = list(map(int,input().split()))
a = []
for i in range(1,len(n)):
  if n[i] in m:
    a.append(n[i])
print(a)
  