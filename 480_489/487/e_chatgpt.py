import sys
input = sys.stdin.readline
from math import lcm

A, B, K = map(int, input().split())
# print(A,B,K)
MOD = 998244353


def period(n):
    r = 0
    for i in range(1, n + 1):
        r = (r * 10 + 9) % n
        if r == 0:
            return i
    return None

am = period(A)
bm = period(B)

if am is None:
  print(-1)
  exit()
elif bm is None:
  print((pow(10, am * K, MOD) - 1) % MOD)
  exit()
elif am % bm == 0:
  print(-1)
  exit()

lm = lcm(am, bm)

def count(x):
    return x // am - x // lm

l = 0
r = am * K * 2
while l < r:
  mid = (l + r) // 2
  # print(l, r, mid)
  # if count(mid) == K:
  #   break
  if count(mid) < K:
    l = mid + 1
  else:
    r = mid
# print(l)

print((pow(10, l, MOD) - 1) % MOD)