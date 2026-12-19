n = list(map(int,input().split()))
x = int(input())
dem = 0
for i in range(len(n)):
  for j in range(len(n)-i):
    if i!=j and n[i]+n[j] == x:
      dem += 1
print(dem)