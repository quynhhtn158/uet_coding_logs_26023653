m = list(map(str,input().split()))
n = str(input())
dem = 0
for i in range(len(n)):
  if m[i: i+len(n)] == n:
    dem += 1
print(dem)
  