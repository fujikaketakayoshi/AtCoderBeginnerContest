import sys
input = sys.stdin.readline
from collections import Counter

N = int(input())
P = [p - 1 for p in map(int, input().split())]

k = 1
while k < N:
    P = [P[P[i]] for i in range(N)]
    k *= 2

cnt = Counter(P)

ans = 0
for c in cnt.values():
    ans += c * (c - 1) // 2

print(ans)