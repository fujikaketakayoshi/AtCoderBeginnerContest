import sys
input = sys.stdin.readline
import math

N, K = map(int, input().split())
A = list(map(int, input().split()))
# print(N, K, A)

MOD = 998244353
com_num = math.comb(N, K)
# print(com_num)

preA = [0] * (N + 1)
for i in range(1, N + 1):
  preA[i] = (preA[i - 1] + A[i - 1]) % MOD
# print(preA)

bekibai = math.comb(N - 1, K - 1)

tot = 0
for i in range(N):
  tot += pow(A[i], 2, MOD) * bekibai % MOD
  tot += A[i] * (preA[-1] - preA[i + 1]) * K % MOD
  tot %= MOD

print(tot)