import sys
input = sys.stdin.readline

N = int(input())
K = list(map(int, input().split()))
# print(N, K)

total = sum(K)

ans = float('INF')
for S in range(1 << N):
    idxs = []
    for i in range(N):
        if (S >> i) & 1:
            # print(i, bin(S >> i), (S >> i) & 1)
            idxs.append(i)
    
    if len(idxs) == 0 or len(idxs) == N:
      continue
    
    A = 0
    for idx in idxs:
      A += K[idx]
    B = total - A
    ans = min(ans, max(A, B))
print(ans)