n = list(map(int,input().split()))
m = list(map(int,input().split()))
a = []
for i in n:
  if i in m and i not in a:
    a.append(i)
print(a)