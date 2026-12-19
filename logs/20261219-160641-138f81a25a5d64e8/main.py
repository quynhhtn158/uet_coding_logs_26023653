# Write your code here
def danh_sach(n,x):
  m = 0
  for i in range(len(n)):
    for j in range(i+1,len(n)-1):
      if n[i] + n[j] == x:
        m += 1

  return m
b = list(map(int,opend(0).read().split()))
n = b[:-1]
x = b[-1]
print(danh_sach(n,x))
            
        
        