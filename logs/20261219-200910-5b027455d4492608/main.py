n = eval(input())
a = []
b = []

for i in range(len(n)):
  if n[i] % 2 == 0:
    a.append(n[i])
    a = sorted(a)
  elif n[i] % 2 == 1:
    b.append(n[i])
    b = (sorted(b), reversed = False)
print(a.append(b))
 