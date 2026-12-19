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

  depth = [-1] * N
  parent = [-1] * N

  depth[0] = 0
  q = deque([0])
  ok = False

  while q:
    u = q.popleft()

    for v in g[u]:
      if depth[v] == -1:
        depth[v] = depth[u] + 1
        parent[v] = u
        q.append(v)

      elif v != parent[u] and u != parent[v]:
        # 閉路を発見（偶数長も含む）
        left = []
        right = []

        # 元のu, vを保持する
        a, b = u, v

        # 深さを揃える
        while depth[a] > depth[b]:
          left.append(a)
          a = parent[a]

        while depth[b] > depth[a]:
          right.append(b)
          b = parent[b]

        # 共通祖先までたどる
        while a != b:
          left.append(a)
          right.append(b)
          a = parent[a]
          b = parent[b]

        # 共通祖先を追加
        left.append(a)

        # 閉路を復元
        ans = left + right[::-1]

        # 復元してから閉路長を判定
        if len(ans) >= 3 and len(ans) % 2 == 1:
          print(len(ans))
          print(*(a + 1 for a in ans))
          ok = True
          break

    if ok:
      break

  if not ok:
    print(-1)