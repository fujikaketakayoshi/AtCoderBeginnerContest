import sys
input = sys.stdin.readline
from collections import deque

T = int(input())

for _ in range(T):
  N, M = map(int, input().split())
  g = [[] for _ in range(N)]
  for _ in range(M):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    g[u].append(v)
    g[v].append(u)

  color = [-1] * N
  parent = [-1] * N

  color[0] = 0
  q = deque([0])
  ok = False
  while q:
    u = q.popleft()
    for v in g[u]:
      if color[v] == -1:
        color[v] = 1 - color[u]
        parent[v] = u
        q.append(v)
      elif color[u] == color[v]:
        # 奇数長の閉路を発見
        left = []
        right = []
        # 共通祖先までたどる
        while u != v:
          left.append(u)
          right.append(v)
          u = parent[u]
          v = parent[v]

        # 共通祖先を追加
        left.append(u)
        
        # 閉路を復元
        ans = left + right[::-1]
        
        print(len(ans))
        print(*(a + 1 for a in ans))
        ok = True
        break
    if ok:
      break
  if not ok:
    print(-1)
