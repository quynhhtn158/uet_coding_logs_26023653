def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  if len(a) != len(b):
    return False
  a_b = {}
  b_a = {}
  for i, j in zip(a, b):
    if i in a_b and a_b[i] != j:
      return False
    if j in b_a and b_a[j] != i:
      return False
    a_b[i] = j
    b_a[j] = i
  return True
a, b = input().split()
print(is_isomorphic(a, b))