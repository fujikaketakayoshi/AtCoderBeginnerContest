import sys
input = sys.stdin.readline
import bisect

N = int(input())
X = list(map(int, input().split()))
P = list(map(int, input().split()))
# print(N, X, P)

preP = [0] * (N + 1)
for i in range(1, N + 1):
  preP[i] = preP[i - 1] + P[i - 1]
# print(preP)

Q = int(input())
for _ in range(Q):
  L, R = map(int, input().split())
  # print(L, R)
  li = bisect.bisect_left(X, L)
  ri = bisect.bisect_right(X, R)
  # print(li, ri)
  print(preP[ri] - preP[li])