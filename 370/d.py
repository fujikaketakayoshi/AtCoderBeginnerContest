import sys
input = sys.stdin.readline
from collections import defaultdict

H, W, Q = map(int, input().split())
# print(H,W,Q)

Hs = defaultdict(set)
Ws = defaultdict(set)

# DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)] 

ans = 0
for _ in range(Q):
  R, C = map(int, input().split())
  # print(R, C)
  
  # if C in Hs[R] and R in Ws[C]:
  if C in Hs[R] or R in Ws[C]:
    l = C - 1
    while l >= 1 and l in Hs[R]:
      l -= 1
    if l > 0:
      Hs[R].add(l)
      Ws[l].add(R)
      ans += 1
    r = C + 1
    while r <= W and r in Hs[R]:
      r += 1
    if r <= W:
      Hs[R].add(r)
      Ws[r].add(R)
      ans += 1
    u = R - 1
    while u >= 1 and u in Ws[C]:
      u -= 1
    if u > 0:
      Ws[C].add(u)
      Hs[u].add(C)
      ans += 1
    b = R + 1
    while b <= H and b in Ws[C]:
      b += 1
    if b <= H:
      Ws[C].add(b)
      Hs[b].add(C)
      ans += 1
  else:
    Hs[R].add(C)
    Ws[C].add(R)
    ans += 1
  # print(Hs)
  # print(Ws)
  # print(ans)
  
print(H * W - ans)