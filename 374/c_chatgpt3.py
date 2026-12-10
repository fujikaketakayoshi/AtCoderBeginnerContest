import sys
input = sys.stdin.readline

N = int(input())
K = list(map(int, input().split()))
# print(N, K)
total = sum(K)
ans = total

def dfs(i, A):
    global ans

    if i == N:
        ans = min(ans, max(A, total - A))
        return

    dfs(i + 1, A)         # Bチームに入れる
    dfs(i + 1, A + K[i])  # Aチームに入れる

dfs(0, 0)
print(ans)