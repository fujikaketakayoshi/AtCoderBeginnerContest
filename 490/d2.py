import sys
input = sys.stdin.readline
from collections import deque

N, M, Y = map(int, input().split())
P = list(map(int, input().split()))
# print(N, M, Y, P)

g = [[] for _ in range(N)]
for _ in range(M):
  u, v, c = map(int, input().split())
  u -= 1
  v -= 1
  c -= 1
  g[u].append((v, c))
  g[v].append((u, c))

ans = float('INF')
for S in range(1 << len(P)):
  cs = []
  y = 0
  for i in range(len(P)):
    if (S >> i) & 1:
      cs.append(i)
      y += P[i]
  # print(cs)
  if y > Y:
    continue
  cs = set(cs)
  q = deque()
  q.append((0, 0))
  visited = [False] * N
  visited[0] = True
  
  while q:
    u, cnt = q.popleft()
    if u == N - 1:
      ans = min(ans, cnt)
      break
    for v, c in g[u]:
      if visited[v] or not c in cs:
        continue
      visited[v] = True
      q.append((v, cnt + 1))
print(-1 if ans == float('INF') else ans)
