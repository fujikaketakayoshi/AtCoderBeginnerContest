import sys
input = sys.stdin.readline

N, K = map(int, input().split())
A = list(map(int, input().split()))
# print(N, K, A)

MOD = 998244353

def comb(n, k):
    if k < 0 or k > n:
        return 0

    k = min(k, n - k)
    a = 1
    b = 1

    for i in range(k):
        a = a * (n - i) % MOD
        b = b * (i + 1) % MOD

    return a * pow(b, -1, MOD) % MOD

preA = [0] * (N + 1)
for i in range(1, N + 1):
  preA[i] = (preA[i - 1] + A[i - 1]) % MOD
# print(preA)

bekibai = comb(N - 1, K - 1)
sekibai = 2 * comb(N - 2, K - 2) % MOD

tot = 0
for i in range(N):
  tot += pow(A[i], 2, MOD) * bekibai % MOD
  tot += A[i] * (preA[-1] - preA[i + 1]) * sekibai % MOD
  tot %= MOD

print(tot)