import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

maxA = -float('inf')
secondA = -float('inf')
maxIdx = -1

for i in range(N):
    if A[i] > maxA:
        secondA = maxA
        maxA = A[i]
        maxIdx = i
    elif A[i] > secondA:
        secondA = A[i]

ans = -float('inf')

for j in range(N):
    if j == maxIdx:
        ans = max(ans, secondA + B[j])
    else:
        ans = max(ans, maxA + B[j])

print(ans)