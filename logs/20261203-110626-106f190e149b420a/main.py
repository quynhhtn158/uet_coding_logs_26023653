def is_prime_number(x:int) -> bool:
    for i in range(2,n):
      if x%i==0:
        return False
      else:
        return True
      

x = int(input())
print(is_prime_number(x))