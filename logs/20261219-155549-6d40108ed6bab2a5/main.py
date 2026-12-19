# Write your code here
def danh_sach(n,x):
  m = {}
  for i in range(len(n)):
    for j in range(len(n)-1):
      if n[i] + n[j] == x:
        (a,b) = (n[i],n[j])
        if (a,b) in m:
          m[(a,b)] += 1
        else:
          m[(a,b)] = 1
        return len(m)
n = list(map(int,input().split()))
x = int(input())
print(danh_sach(n,x))
            
        
        