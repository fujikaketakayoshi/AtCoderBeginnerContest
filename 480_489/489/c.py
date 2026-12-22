import sys
input = sys.stdin.readline
import bisect

N, Q = map(int, input().split())
# print(N, Q)

Ls = []
Rs = []
for _ in range(N):
  L, R = map(int, input().split())
  Ls.append(L)
  Rs.append(R)

Ls.sort()
Rs.sort()

# print(Ls)
# print(Rs)

for _ in range(Q):
  S, E = map(int, input().split())
  # print(S, E)
  preS = bisect.bisect_right(Rs, S)
  aftE = len(Ls) - bisect.bisect_left(Ls, E)
  print(preS + aftE)