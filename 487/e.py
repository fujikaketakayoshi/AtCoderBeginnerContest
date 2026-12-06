import sys
input = sys.stdin.readline
from collections import defaultdict

A, B, K = map(int, input().split())
# print(A,B,K)
MOD = 998244353

def div(n):
  divisors = []
  for i in range(1, 10 ** 6):
    if n % i == 0:
      shou = n // i
      if shou <= 10 ** 6:
        divisors.append((i, shou))
  return divisors

cnt = defaultdict(list)
ns = []
r = 40
for i in range(1, r + 1):
  n = int('9' * i)
  # print(i, n)
  if n > 10 ** r:
    break
  ds = div(n)
  for d, d2 in ds:
    cnt[d].append(d2)
  # ns.append((n, tuple(ds)))

# print(cnt)
# print(cnt[A])

if A not in cnt:
  print(-1)