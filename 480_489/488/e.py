import sys
input = sys.stdin.readline

N, K = map(int, input().split())
A = list(map(int, input().split()))
# print(N, K, A)

preA = [0] * (N + 1)
for i in range(N):
  preA[i + 1] = preA[i] + A[i]
# print(preA)

ans = []
for l in range(N):
  for r in range(l, N):
    lr = r - l + 1
    lrA = preA[r + 1] - preA[l]
    avg = lrA / lr
    ans.append(avg)

ans.sort()

print(int(ans[K - 1]))
