# Write your code here
def danh_sach(n,x):
  m = 0
  for i in range(len(n)):
    for j in range(len(n)-1):
      if n[i] + n[j] == x:
        m += 1

  return m
b = list(map(int,open(0).read().split()))
n = b[:-1]

x = int(input())
print(danh_sach(n,x))
            
        
        