import sys
input = sys.stdin.readline

N = int(input())
K = list(map(int, input().split()))
# print(N, K)
total = sum(K)
ans = total

for S in range(1 << (N - 1)):
    A = 0
    for i in range(N - 1):
        if (S >> i) & 1:
            A += K[i]

    B = total - A
    ans = min(ans, max(A, B))
print(ans)