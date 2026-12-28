import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**7)
from collections import defaultdict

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

for S in range(1 << 8):
    idx = []
    for i in range(N):
        if (S >> i) & 1:
            idx.append(i)
    print(idx)

ans = float('INF')

def dfs(u, cnt):
  global ans
  if u == N - 1:
    y = 0
    # print(cnt, cnt.keys(), sum(cnt.values()))
    for k, v in cnt.items():
      if v > 0:
        y += P[k]
    if y <= Y:
      ans = min(ans, sum(cnt.values()))
    return
  for v, c in g[u]:
    if visited[v]:
      continue
    visited[v] = True
    cnt[c] += 1
    dfs(v, cnt)
    cnt[c] -= 1
    visited[v] = False


visited = [False] * N
visited[0] = True
cnt = defaultdict(int)
dfs(0, cnt)
print(-1 if ans == float('INF') else ans)
