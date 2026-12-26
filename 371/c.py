import sys
input = sys.stdin.readline
from itertools import permutations

N = int(input())
MG = int(input())
print(N, MG)

G = set()
Gdeg = [0] * N
for _ in range(MG):
  u, v = map(int, input().split())
  u -= 1
  v -= 1
  Gdeg[u] += 1
  Gdeg[v] += 1
  G.add((u, v))

MH = int(input())
H = set()
Hdeg = [0] * N
for _ in range(MH):
  a, b = map(int, input().split())
  a -= 1
  b -= 1
  Hdeg[a] += 1
  Hdeg[b] += 1
  H.add((a, b))

A = []
for n in range(N - 1):
  row = [0] * (n + 1)  + list(map(int, input().split()))
  A.append(row)
A.append([0] * N)

print(G)
print(H)
print(A)

ans2 = float('INF')
for p in list(permutations(range(0, N))):
  tmp = set()
  for a, b in H:
    edge = tuple(sorted([p[a], p[b]]))
    tmp.add(edge)
  diff = G ^ tmp
  ans = 0
  for u, v in diff:
    ans += A[u][v]
  print(ans)
  ans2 = min(ans2, ans)

print(ans2)