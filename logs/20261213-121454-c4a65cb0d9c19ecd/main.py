n = list(map(int,input().split()))
m = []
for i in range(1,len(n)-1):
  if n[i-1]<n[i] and n[i+1]<n[i]:
    m.append(n[i])
print(sum(m))
    