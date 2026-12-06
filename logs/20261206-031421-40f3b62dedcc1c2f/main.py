def uses_only(word: str, available: str) -> bool:
    # Add your code here
  word = word.lower()
  available = available.lower()
  for i in word:
    if i not in available:
      return False
    return True
def uses_all(word: str, required: str) -> bool:
    # Add your code here
  word = word.lower()
  required = required.lower()
  for i in word:
    if i not in required:
      return False
  return True

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))