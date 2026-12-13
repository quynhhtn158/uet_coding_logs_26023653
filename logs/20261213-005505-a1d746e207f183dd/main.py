n = list(map(int,input().split()))
for i in n: 
  if n[i] > n[i+1]:
    print("Giam")
  elif n[i] < n[i+1]:
    print("Tang")
print("Vo danh")