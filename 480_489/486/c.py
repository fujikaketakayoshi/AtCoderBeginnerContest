import sys
input = sys.stdin.readline

N, K = map(int, input().split())
S = input().strip()
# print(N, K, S)

rs = list(S)
# print(rs)

ans = 0
for i in range(N):
  if rs[i] == 'o':
    ans += 1
    rs[i] = '.'
    j = i + K
    while j < N and rs[j] == 'o':
      rs[j] = '.'
      j += K

print(ans)
