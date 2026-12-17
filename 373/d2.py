import sys
input = sys.stdin.readline
from collections import deque

N, M = map(int, input().split())
# print(N, M)
graph = [[] for _ in range(N)]
for _ in range(M):
  u, v, w = map(int, input().split())
  u -= 1
  v -= 1
  graph[u].append((v, w))
  graph[v].append((u, -w))
# print(graph)

q = deque()
x = [None] * N

for s in range(N):
  if x[s] is not None:
    continue
  q.append(s)
  x[s] = 0
  while q:
    u = q.popleft()
    for v, w in graph[u]:
      if x[v] is None:
        x[v] = x[u] + w
        q.append(v)

print(*x)