import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**7)

T = int(input())

def dfs(s, u, vs):
  # print(s, u, vs)
  for v in g[u]:
    if s == v and len(vs) >= 3 and len(vs) % 2 == 1:
      return vs
    if visited[v]:
      continue
    visited[v] = True
    vs.append(v)
    rt = dfs(s, v, vs)
    if rt:
      return rt
    else:
      return False
    vs.pop()
    visited[v] = False
  return False

for _ in range(T):
  N, M = map(int, input().split())
  # print(N, M)
  g = [[] for _ in range(N)]
  rg = [[] for _ in range(N)]
  edges = []
  deg = [0] * N
  for _ in range(M):
    u, v = sorted(map(int, input().split()))
    # print(u, v)
    u -= 1
    v -= 1
    g[u].append(v)
    g[v].append(u)
    deg[u] += 1
  # print(g)
  # print(deg)
  deg2 = []
  for i in range(N):
    deg2.append((deg[i], i)) 
  deg2.sort(reverse=True)
  
  ok = False
  for d, i in deg2:
    visited = [False] * N
    if d <= 1:
      continue
    visited[i] = True
    ans = dfs(i, i, [i])
    if ans:
      ok = True
      ans2 = [a + 1 for a in ans]
      print(len(ans))
      print(*ans2)
      break
  if not ok:
    print(-1)