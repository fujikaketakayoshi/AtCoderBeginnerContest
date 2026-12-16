import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

maxA = A[0]
ans = -float('inf')

for j in range(1, N):
    ans = max(ans, maxA + B[j])
    maxA = max(maxA, A[j])

print(ans)