import sys
input = sys.stdin.readline

N = int(input())

ms = []
for _ in range(N):
  L, P = map(int, input().split())
  ms.append((L, P))

gl = ms[-1][0]
if gl > N:
  print(-1)
  exit()

dp = [float('INF')] * (N + 2)
dp[1] = 0
l = 1
for L, P in ms:
  for l in range(N, 0, -1):
    if l < L:
      continue
    else:
      dp[l + 1] = min(dp[l + 1], dp[l] + P)

# print(dp)
print(dp[gl] + ms[-1][1] if dp[gl] != float('INF') else -1)