import sys
input = sys.stdin.readline

N = int(input())
ms = [tuple(map(int, input().split())) for _ in range(N)]

INF = float('inf')
dp = [[INF] * (N + 1) for _ in range(N + 1)]
dp[0][1] = 0

for i in range(N - 1):
    L, P = ms[i]

    for j in range(1, i + 2):
        # 戦う場合
        if j >= L:
            dp[i + 1][j + 1] = min(
                dp[i + 1][j + 1],
                dp[i][j] + P
            )

        # 戦わない場合
        dp[i + 1][j] = min(
            dp[i + 1][j],
            dp[i][j]
        )

gl, gp = ms[-1]

if gl <= N and dp[N - 1][gl] != INF:
    print(dp[N - 1][gl] + gp)
else:
    print(-1)