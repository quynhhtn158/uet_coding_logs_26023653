m = list(map(str,input().split()))
n = str(input())
dem = 0
for i in range(len(n)):
  if m[i] == n:
    dem += 1
print(dem)
  