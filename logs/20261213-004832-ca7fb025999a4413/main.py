a = input().split()
d = {}
for i in range(0,len(a),2):
  key = a[i]
  value = int(a[i + 1])
  d[key] = value
k = int(input())
d1 = {key: value for key, value in d.items() if value > k}
print(d1)