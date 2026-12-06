def hamming_distance(x: int, y: int) -> int:

  while x > 0 and y>0 :
    if x % 2 != y % 2:
    
    x //= 2
    y //= 2
  return count
    # Add your code here
   
x, y = map(int, input().split())
print(hamming_distance(x, y))