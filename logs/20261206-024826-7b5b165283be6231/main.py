def sum_of_digits(n: int) -> int:
    # Add your code here
  m = 0
  while n > 0:
   m += n % 10
   n //= 10
  return m

n = int(input())
print(sum_of_digits(n))