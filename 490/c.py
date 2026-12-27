import sys
input = sys.stdin.readline

N = int(input())
S1 = ['#'] + list(input().strip()) + ['#']
S2 = ['#'] + list(input().strip()) + ['#']
print(N, S1, S2)
N += 2

j = 0
for i in range(N):
  if (S1[i] == '#' and S2[i] == '#') or S1[i] == 'o' or S2[i] == 'o':
    j += 1
  elif (S1[i] == '.' and S2[i] == '#') or (S1[i] == '#' and S2[i] == '.'):
    if S1[i] == '.':
      S1[i] = 'o'
    elif S2[i] == '.':
      S2[i] = 'o'
    l = i - 1
    while j <= l and S1[l] == '.' and S2[l] == '.':
      if S1[l + 1] == 'o':
        S2[l] = 'o'
      elif S2[l + 1] == 'o':
        S1[l] = 'o'
      l -= 1
    r = i + 1
    while r < N and S1[r] == '.' and S2[r] == '.':
      if S1[r - 1] == 'o':
        S2[r] = 'o'
      elif S2[r - 1] == 'o':
        S1[r] = 'o'

print(S1)
print(S2)