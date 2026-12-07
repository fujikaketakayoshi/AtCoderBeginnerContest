import sys
input = sys.stdin.readline
import math

S = input().strip()
# print(S)
N = len(S)

cnt = [0] * 26
pre = [False] * 26
ans = 0
cnt2 = [0] * 26
for j, c in enumerate(S):
  idx = ord(c) - ord('A')
  cnt2[idx] += 1
  for i in range(0, 26):
    if pre[i] and idx != i:
      cnt[i] += 1
  # if pre[idx] and j == N - 1 and S[j] == S[j - 1]:
  #   ans += cnt[idx]
  if pre[idx] and j + 1 < N and j - 1 >= 0 and S[j + 1] == S[j] == S[j - 1]:
    ans += cnt[idx]
    cnt[idx] = 0
  elif pre[idx] and j + 1 < N and S[j + 1] == S[j]:
    # print('succ', c)
    cnt[idx] += 1
  elif pre[idx] and j != N - 1:
    ans += cnt[idx]
    cnt[idx] = 0
  else:
    pre[idx] = True
  # print(j, c, ans, cnt)

idx = ord(S[-1]) - ord('A')
ans += cnt[idx]

# print(cnt)
# print(ans)
# print(cnt2)

for c in cnt2:
  if c >= 3:
    ans += math.comb(c, 3)

print(ans)