m = map(str,input().split())
n = str(input())
dem = 0
for i in range(m):
  if i == n:
    dem += 1
print(dem)
  