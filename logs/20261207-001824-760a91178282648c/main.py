def uses_only(word, aivailable):
  return set(word.lower()) <= set(aivailable.lower())
def uses_all(word, required):
  return set(required.lower()) <= set(word.lower())
def check_word(word, aivailable, required):
  return (
    len(word) >= 4
    and uses_all(word, required)
    and uses_only(word, aivailable)
  )
def word_score(word, aivailable):
  return (1 if len (word) == 4 else len(word)) + ( 7 if uses_all(word, aivailable) else 0)
avail, req, n = input().strip(), input().strip(), int(input())
tong = 0
for _ in range(n):
  w = input().strip()
  s = word_score(w, avail) if check_word(w, avail, req) else 0
  tong += s
  print(w,s)
print(f'Total: {tong}')