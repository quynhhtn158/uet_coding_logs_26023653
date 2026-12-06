def hamming_distance(x: int, y: int) -> int:
  count = 0
  while x > 0 or y>0 :
    
    x = x % 2
    x = x // 2
    count += 1
  return count
    # Add your code here
   
x, y = map(int, input().split())
print(hamming_distance(x, y))