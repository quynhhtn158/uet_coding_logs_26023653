n = list(map(int,input().split()))
tang = True
giam = True
for i in range(len(n)-1):
  if n[i] >= n[i+1]:
    tang = False
  elif n[i+1] >= n[i]:
    giam = False
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")
  