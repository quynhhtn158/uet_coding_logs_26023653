def is_perfect_number(x:int) -> bool:
    # Add your code here
  if x <= 1:
    return False
  tong_uoc = 0
  i = 1
  while i < x:
    if x % i == 0:
      tong_uoc += i
    i += 1
  return tong_uoc == x

x = int(input())
print(is_perfect_number(x))