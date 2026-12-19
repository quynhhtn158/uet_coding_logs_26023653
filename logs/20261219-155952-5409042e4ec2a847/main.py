# Write your code here
def danh_sach(n,x):
  m = 0
  for i in range(len(n)):
    for j in range(len(n)-1):
      if n[i] + n[j] == x:
        m += 1

   return len(m)
n = list(map(int,input().split()))
x = int(input())
print(danh_sach(n,x))
            
        
        