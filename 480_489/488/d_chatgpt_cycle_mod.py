import sys
input = sys.stdin.readline
from collections import deque

N = int(input())
P = [p - 1 for p in map(int, input().split())]

# 逆辺の隣接リスト
rev = [[] for _ in range(N)]
for i in range(N):
    rev[P[i]].append(i)

dist = [-1] * N
ans = 0

for s in range(N):
    if dist[s] != -1:
        continue

    # ① 閉路（弱連結成分）検出
    visited = {}
    v = s
    d = 0

    while v not in visited:
        visited[v] = d
        v = P[v]
        d += 1

    v0 = v
    m = d - visited[v]

    # ② 逆辺BFS
    q = deque([v0])
    dist[v0] = 0
    cnt = [0] * m

    while q:
        v = q.popleft()
        cnt[dist[v] % m] += 1

        for u in rev[v]:
            if dist[u] != -1:
                continue

            dist[u] = dist[v] + 1
            q.append(u)

    # ③ 組合せの計算
    for c in cnt:
        ans += c * (c - 1) // 2

print(ans)