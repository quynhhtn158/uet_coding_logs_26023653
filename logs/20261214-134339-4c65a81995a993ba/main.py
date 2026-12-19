
n = list(map(int,input().split()))
print(n)
a = []
for i in n:
  if i in m and i not in a:
    a.append(i)
print(a)