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

visited = set()
q = deque()
x = [None] * N

for s in range(N):
  if s in visited:
    continue
  q.append(s)
  visited.add(s)
  
  while q:
    u = q.popleft()
    for v, w in graph[u]:
      if x[u] is None and x[v] is None:
        x[u] = 0
        x[v] = w
      elif x[v] is None:
        x[v] = x[u] + w
      else:
        continue
      q.append(v)
      visited.add(v)

print(*x)