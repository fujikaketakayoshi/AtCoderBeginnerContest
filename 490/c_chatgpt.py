import sys
input = sys.stdin.readline

N = int(input())
S1 = input().strip()
S2 = input().strip()

INF = 10**9
dp = [0, -INF, -INF]

for i in range(N):
    ndp = [max(dp), -INF, -INF]

    if S1[i] == '.':
        ndp[1] = max(dp[0], dp[2]) + 1

    if S2[i] == '.':
        ndp[2] = max(dp[0], dp[1]) + 1

    dp = ndp

print(max(dp))