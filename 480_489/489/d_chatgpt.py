import sys
input = sys.stdin.readline
from collections import deque

N = int(input())
A = [a - 1 for a in map(int, input().split())]

indeg = [0] * N

for a in A:
    indeg[a] += 1

# print(indeg)

q = deque()

for i in range(N):
    if indeg[i] == 0:
        q.append(i)

ans = N

while q:
    u = q.popleft()
    ans -= 1

    v = A[u]
    indeg[v] -= 1

    if indeg[v] == 0:
        q.append(v)
    # print(indeg)
print(ans)