m = map(str,input().split())
n = str(input())
dem = 0
for i in m:
  if i == n:
    dem += 1
  print(dem)
  