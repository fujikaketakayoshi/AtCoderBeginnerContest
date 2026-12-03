import sys
input = sys.stdin.readline

N = int(input())
ms = [tuple(map(int, input().split())) for _ in range(N)]

gl, gp = ms[-1]

if gl > N:
    print(-1)
    exit()

INF = float('inf')
dp = [INF] * (gl + 1)
dp[1] = 0

for L, P in ms[:-1]:
    for l in range(gl - 1, L - 1, -1):
        dp[l + 1] = min(dp[l + 1], dp[l] + P)

print(dp[gl] + gp if dp[gl] != INF else -1)