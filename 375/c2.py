import sys
input = sys.stdin.readline

N = int(input())

grid = []
for _ in range(N):
  A = list(input().strip())
  grid.append(A)
print(grid)


for i in range(1, N // 2 + 1):
  ngrid = []
  for row in grid:
    ngrid.append(row.copy())
  i = 1
  s = i
  e = N + 1 - i
  for x in range(s, e + 1):
    for y in range(s, e + 1):
      # print(x, y, N + 1 - x)
      # if 1 <= c < N + 1 and 1 <= N + 1 - r < N + 1:
      # print(x - 1, y - 1, y - 1, N + 1 - x - 1)
      ngrid[y - 1][N + 1 - x - 1] = grid[x - 1][y - 1]
  grid = []
  for row in ngrid:
    grid.append(row.copy())

for row in ngrid:
  print(''.join(row))
