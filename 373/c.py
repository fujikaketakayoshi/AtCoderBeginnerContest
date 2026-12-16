import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
# print(N, A, B)

maxA = max(A)
maxB = max(B)
print(maxA + maxB)