n = list(map(int,input().split()))
m = list(map(int,input().split()))
a = []
for i in range(len(n)):
  if n[i] in m and n[i] not in a :
    a.append(n[i])
print(a)
  