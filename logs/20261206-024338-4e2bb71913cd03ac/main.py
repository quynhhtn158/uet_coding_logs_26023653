def sum_of_digits(n: int) -> int:
    # Add your code here
  m = 0
  while i <= n:
    m += i
    i += 1
  return m == n

n = int(input())
print(sum_of_digits(n))