def count_occurrences(arr:list,x:int):
  m = 0
  for i in range(len(arr)-1):
    if arr[i] == x:
      m += 1
  return m
arr = list(map(int,input().split()))
x = int(input())
print(count_occurrences(arr,x))