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
ansT = setT.copy()
if len(S) > len(T) or len(S) * 2 < len(T):
  print(-1)
  exit()
S.sort()
T.sort()

# print(S, T)
sS = []
prer = S[0][0]
prec = S[0][1]
for r, c in S[1:]:
  sS.append((r - prer, c - prec))
# print(sS)

ans = []
ansT = set()
for r, c in T[:-len(S)]:
  kr = r - S[0][0]
  kc = c - S[0][1]
  ok = True
  tmpT = set()
  tmpT.add((r, c))
  for sr, sc in sS:
    # print(r, c, r + sr, c + sc, (r + sr, c + sc) not in setT)
    if (r + sr, c + sc) not in setT:
      ok = False
      break
    else:
      tmpT.add((r + sr, c + sc))
  if ok:
    ans.append((kr, kc))
    ansT = ansT | tmpT
  if len(ans) == 2:
    break

if ansT == setT:
  print(len(ans))
  for r, c in ans:
    print(r, c)
else:
  print(-1)