import sys
input = sys.stdin.readline

S = list(input().strip())
T = list(input().strip())
# print(S, T)

asc = []
desc = []
for i in range(len(S)):
  if S[i] < T[i]:
    asc.append((i, S[i], T[i]))
  elif S[i] > T[i]:
    desc.append((i, S[i], T[i]))

# print(asc)
# print(desc)

X = []
for i, s, t in desc:
  S[i] = t
  X.append(S.copy())

for i, s, t in reversed(asc):
  S[i] = t
  X.append(S.copy())

# print(X)
print(len(X))
for x in X:
  print(''.join(x))
