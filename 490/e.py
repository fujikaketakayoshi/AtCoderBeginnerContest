import sys
input = sys.stdin.readline

N, K = map(int, input().split())
A = list(map(int, input().split()))
# print(N, K, A)

class SegTreeMin:
    def __init__(self, A):
        n = len(A)

        self.size = 1
        while self.size < n:
            self.size *= 2

        self.data = [float("inf")] * (self.size * 2)

        for i in range(n):
            self.data[self.size + i] = A[i]

        for i in range(self.size - 1, 0, -1):
            self.data[i] = min(
                self.data[i * 2],
                self.data[i * 2 + 1]
            )

    def update(self, i, value):
        i += self.size
        self.data[i] = value

        while i > 1:
            i //= 2
            self.data[i] = min(
                self.data[i * 2],
                self.data[i * 2 + 1]
            )

    def query(self, l, r):
        l += self.size
        r += self.size

        ans = float("inf")

        while l < r:
            if l % 2 == 1:
                ans = min(ans, self.data[l])
                l += 1

            if r % 2 == 1:
                r -= 1
                ans = min(ans, self.data[r])

            l //= 2
            r //= 2

        return ans

seg = SegTreeMin(A)

ans = 0
for k in range(K, 1, -1):
  for i in range(N - k + 1):
    diff = seg.query(i, i + k)
    # print(diff)
    if diff > 0:
      ans += diff
      for j in range(k):
        seg.update(i + j, A[i + j] - diff)
        A[i + j] -= diff
    # print(A)

print(ans + sum(A))