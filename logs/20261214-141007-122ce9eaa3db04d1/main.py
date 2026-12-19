# Write your code here
n = list(map(int,input().split()))
k = int(input())
m = []
for i in range(len(n)):
  for j in range(i+1,len(n)):
    if n[i] + n[j] == k:
      a = [n[i],n[j]]
      b = tuple(a)
      if a not in m:
        m.append(b)
print(list(sorted(m)))