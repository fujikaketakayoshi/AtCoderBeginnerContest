import sys
input = sys.stdin.readline

N, M = map(int, input().split())
# print(N, M)

S = []
for _ in range(N):
  sr, sc = map(int, input().split())
  S.append((sr, sc))
T = []
setT = set()
for _ in range(M):
  tr, tc = map(int, input().split())
  T.append((tr, tc))
  setT.add((tr, tc))
if len(S) > len(T) or len(S) * 2 < len(T):
  print(-1)
  exit()
S.sort()
T.sort()

ansT = set()
kr = T[0][0] - S[0][0]
kc = T[0][1] - S[0][1]
for sr, sc in S:
  tr = kr + sr
  tc = kc + sc
  if (tr, tc) in setT:
    ansT.add((tr, tc))
if ansT == setT and len(ansT) == len(S):
  print(1)
  print(kr, kc)
  exit()

ans = [(kr, kc)]
ans2T = set()
kr = T[-1][0] - S[-1][0]
kc = T[-1][1] - S[-1][1]
for sr, sc in S:
  tr = kr + sr
  tc = kc + sc
  if (tr, tc) in setT:
    ans2T.add((tr, tc))
ans.append((kr, kc))
# print(ansT, ans2T, ansT | ans2T)
if len(ansT) == len(S) and len(ans2T) == len(S) and setT == ansT | ans2T:
  print(2)
  for kr, kc in ans:
    print(kr, kc)
else:
  print(-1)