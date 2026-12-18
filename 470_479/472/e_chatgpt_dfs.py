import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**7)

T = int(input())

def dfs(u, p, vs):
  for v in g[u]:
    d = depth[u] + 1 - depth[v]
    if v != p and visited[v] and d >= 3 and d % 2 == 1:
      # print('target', u, v, vs, d)
      return vs[depth[v]:]
    if visited[v]:
      continue
    
    visited[v] = True
    vs.append(v)
    depth[v] = depth[u] + 1
    rt = dfs(v, u, vs)
    if rt:
      return rt
    vs.pop()
  return False

for _ in range(T):
  N, M = map(int, input().split())
  # print(N, M)
  g = [[] for _ in range(N)]
  rg = [[] for _ in range(N)]
  edges = []
  for _ in range(M):
    u, v = sorted(map(int, input().split()))
    # print(u, v)
    u -= 1
    v -= 1
    g[u].append(v)
    g[v].append(u)
  # print(g)
  # print(deg)
  
  visited = [False] * N
  visited[0] = True
  depth = [-1] * N
  depth[0] = 0
  ans = dfs(0, -1, [0])
  if ans:
    ans2 = [a + 1 for a in ans]
    print(len(ans))
    print(*ans2)
  else:
    print(-1)