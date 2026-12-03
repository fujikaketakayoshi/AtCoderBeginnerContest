import sys
input = sys.stdin.readline
from itertools import groupby

T = int(input())

for _ in range(T):
    N, M = map(int, input().split())

    edges = []

    for _ in range(M):
        u, v, c = map(int, input().split())
        edges.append((c, u, v))

    edges.sort()

    dp = [0] * (N + 1)

    for c, group in groupby(edges, key=lambda e: e[0]):
        tmp = []

        for _, u, v in group:
            tmp.append((v, dp[u] + c))
            tmp.append((u, dp[v] + c))

        for v, cost in tmp:
            dp[v] = max(dp[v], cost)

    print(max(dp))