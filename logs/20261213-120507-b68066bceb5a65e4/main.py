n = list(map(int,input().split()))
for i in range(len(n)-1):
  if n[i] > n[i+1]:
    print("Giam")
  elif n[i+1] > n[i]:
    print("Tang")
  else:
    print("Vo danh")
  