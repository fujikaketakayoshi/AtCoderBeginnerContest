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

s = sum(A) % MOD
sq = sum(a * a for a in A) % MOD

ans = sq * comb(N - 1, K - 1)
ans += (s * s - sq) * comb(N - 2, K - 2)

print(ans % MOD)