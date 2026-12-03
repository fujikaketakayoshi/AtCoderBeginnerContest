import sys
input = sys.stdin.readline
from functools import cache
sys.setrecursionlimit(10**7)

T = int(input())

@cache
def dfs(u, lastC):
  totalC = 0
  for v, c in g[u]:
    if c <= lastC:
      continue
    totalC = max(totalC, dfs(v, c) + c)
  return totalC

for _ in range(T):
  N, M = map(int, input().split())
  # print(N, M)
  
  g = [[] for _ in range(N + 1)]
  for _ in range(M):
    U, V, C = map(int, input().split())
    # print(U, V, C)
    g[U].append((V, C))
    g[V].append((U, C))
  
  # print(g)
  dfs.cache_clear()
  ans = 0
  for i in range(1, N + 1):
    ans = max(ans, dfs(i, 0))
  print(ans)
  
  