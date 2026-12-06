def Max_Of_Two(a: int, b: int) -> int:
    # Write your code here
  if a>b:
    print(a)
  elif b>a:
    print(b)
    pass


a, b = map(int, input().split())
print(Max_Of_Two(a, b))