import sys
input = sys.stdin.readline

N = int(input())
grid = [list(input().strip()) for _ in range(N)]

ngrid = [[''] * N for _ in range(N)]

for x in range(N):
    for y in range(N):
        cnt = min(x, y, N - 1 - x, N - 1 - y) + 1
        cnt %= 4

        nx, ny = x, y

        for _ in range(cnt):
            nx, ny = ny, N - 1 - nx

        ngrid[nx][ny] = grid[x][y]

for row in ngrid:
    print(''.join(row))