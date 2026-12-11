import sys
input = sys.stdin.readline
import math

N, S, T = map(int, input().split())
# print(N, S, T)

lines = []
for _ in range(N):
  A, B, C, D = map(int, input().split())
  lines.append(((A, B), (C, D)))

# print(lines)
ans = float('INF')

def dfs(x, y, i, sec):
  global ans
  ab, cd = lines[i]
  a, b = ab
  c, d = cd
  ldis = math.sqrt((a - c) ** 2 + (b - d) ** 2)
  lsec = ldis / T
  abdis = math.sqrt((a - x) ** 2 + (b - y) ** 2)
  absec = abdis / S
  cddis = math.sqrt((c - x) ** 2 + (d - y) ** 2)
  cdsec = cddis / S
  if len(used) == N:
    ans = min(ans, sec + lsec + absec, sec + lsec + cdsec)
    # print('goal', sec + lsec + absec, sec + lsec + cdsec)
    return
  for j in range(N):
    if j in used:
      continue
    used.add(j)
    # abを始点
    dfs(c, d, j, sec + lsec + absec)
    # cdを始点
    dfs(a, b, j, sec + lsec + cdsec)
    used.remove(j)
  
used = set()
# print(used)
for i in range(N):
  used.add(i)
  dfs(0, 0, i, 0)
  used.remove(i)

print(ans)