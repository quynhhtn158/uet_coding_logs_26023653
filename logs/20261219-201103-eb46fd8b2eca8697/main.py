n = eval(input())
a = []
b = []

for i in range(len(n)):
  if n[i] % 2 == 0:
    a.append(n[i])
  elif n[i] % 2 == 1:
    b.append(n[i])
a = sorted(a)
b = (sorted(b), reversed = False)
print(a+b)
 