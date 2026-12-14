import sys
input = sys.stdin.readline
from collections import defaultdict

N, K = map(int, input().split())
A = list(map(int, input().split()))
# print(N, K, A)

preA = [0] * (N + 1)
for i in range(N):
  preA[i + 1] = preA[i] + A[i]
# print(preA)

class BIT:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, i, x):
        i += 1
        while i <= self.n:
            self.bit[i] += x
            i += i & -i

    def sum(self, i):
        # [0, i)
        s = 0
        while i > 0:
            s += self.bit[i]
            i -= i & -i
        return s

    def range_sum(self, l, r):
        return self.sum(r) - self.sum(l)

    def lower_bound(self, w):
        """
        sum(idx) >= w となる最小 idx を返す
        """
        if w <= 0:
            return 0

        x = 0
        k = 1 << (self.n.bit_length() - 1)

        while k:
            if x + k <= self.n and self.bit[x + k] < w:
                w -= self.bit[x + k]
                x += k
            k >>= 1

        return x

def check(x):
    # (preA[r] - preA[l]) / (r - l) = x
    # preA[r] - preA[l] < xr - xl
    # preA[r] - xr < preA[l] - xl
    # B[r] < B[l]
    B = [preA[i] - x * i for i in range(N + 1)]
    
    vi = {}
    for i, b in enumerate(sorted(set(B))):
      vi[b] = i
    
    bit = BIT(len(B))
    cnt = 0
    for b in B:
      bit.add(vi[b], 1)
      cnt += bit.range_sum(vi[b] + 1, len(B))
    return cnt >= K

l = 0
r = 10 ** 9 + 1
while l < r: 
  mid = (l + r) // 2
  if check(mid):
    r = mid
  else:
    l = mid + 1
print(l - 1)