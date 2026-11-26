import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
T = input().strip()
# print(N, M, K, T)

anss = []
for _ in range(N):
  S = input().strip()
  anss.append(list(S))
# print(anss)

cand = set(range(N))
winner = set()
kcnt = [{'winner': {}, 'cand': cand.copy()}]
for k in range(K):
  c = set()
  w = set()
  for n in range(N):
    if anss[n][k] == T[k]:
      c.add(n)
    else:
      w.add(n)
  print(k, c & cand)
  if len(winner) == M:
    cand = {}
  elif len(c & cand) <= M - len(winner):
    for i in c & cand:
      winner.add(i)
    for i in c:
      cand.discard(i)
  else:
    cand = c & cand
  kcnt.append({'c': c, 'w': w, 'winner': winner.copy(), 'cand': cand.copy()})
print(kcnt)

Q = int(input())
print(Q)
for q in range(Q):
  i, j  = map(int, input().split())
  print(i, j)
  i -= 1
  j -= 1
  if i + 1 in kcnt[j + 1]['winner']:
    print(q, 'cw')
  else:
    print(q, 'wc')