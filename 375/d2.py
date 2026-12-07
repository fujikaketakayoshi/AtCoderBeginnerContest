import sys
input = sys.stdin.readline
import math

S = input().strip()
# print(S)
N = len(S)

def run_length_encoding(seq):
    if not seq:
        return []

    res = []
    prev = seq[0]
    cnt = 1

    for x in seq[1:]:
        if x == prev:
            cnt += 1
        else:
            res.append((prev, cnt))
            prev = x
            cnt = 1

    res.append((prev, cnt))
    return res

rS = run_length_encoding(S)
rN = len(rS)

ps = [[0] * (rN + 1) for _ in range(0, 26)]
for i in range(26):
  for j in range(rN):
    c, s = rS[j]
    add = 0
    if i == ord(c) - ord('A'):
      add = s
    ps[i][j + 1] = ps[i][j] + add

# print(ps)

ans = 0
for i in range(1, rN - 1):
  c, s = rS[i]
  idx = ord(c) - ord('A')
  for j in range(26):
    if idx != j:
      l = ps[j][i]
      r = ps[j][-1] - ps[j][i + 1]
      ans += l * r * s

for i in range(26):
    ans += math.comb(ps[i][-1], 3)

print(ans)