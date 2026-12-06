import sys
input = sys.stdin.readline
from collections import deque

N = int(input())
# print(N)

A = []
for _ in range(N):
  row = list(map(int, input().split()))
  A.append(row)

# print(A)

DIRS = [(-1,0),(0,1),(1,0),(0,-1)]

q = deque()
q.append((0, 0, A[0][0], 1))
visited = [[False] * N for _ in range(N)]
visited[0][0] = True

while q:
  y, x, k, cnt = q.popleft()
  if y == N - 1 and x == N - 1:
    print(cnt)
    exit()
  for dy, dx in DIRS:
    ny = y + dy
    nx = x + dx
    if not (0 <= ny < N and 0 <= nx < N) or visited[ny][nx]:
      continue
    if ((cnt + 1) % 2 == 0 and A[y][x] <= A[ny][nx]) or ((cnt + 1) % 2 == 1 and A[y][x] >= A[ny][nx]):
      continue
    q.append((ny, nx, A[ny][nx], cnt + 1))
    visited[ny][nx] = True

print(-1)