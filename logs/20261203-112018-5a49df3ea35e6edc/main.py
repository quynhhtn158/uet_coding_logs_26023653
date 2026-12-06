def factorial(n: int) -> int:
    i = 1
    while n>=1:
      i *= n
      n -= 1
      return i

n = int(input())
print(factorial(n))