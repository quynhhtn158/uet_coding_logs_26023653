n = list(map(int,input().split()))
x = int(input())
dem = 0
for i in range(len(n)):
  for j in range(i+1,len(n)):
    if i!=j and n[i]+n[j] == x:
      dem += 1
print(dem)