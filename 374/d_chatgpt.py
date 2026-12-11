import math

N, S, T = map(int, input().split())
lines = [tuple(map(int, input().split())) for _ in range(N)]

ans = float('inf')
used = set()

def dfs(x, y, sec):
    global ans

    if len(used) == N:
        ans = min(ans, sec)
        return

    for i in range(N):
        if i in used:
            continue

        a, b, c, d = lines[i]

        lsec = math.hypot(a - c, b - d) / T
        absec = math.hypot(a - x, b - y) / S
        cdsec = math.hypot(c - x, d - y) / S

        used.add(i)

        # ABからCDへ
        dfs(c, d, sec + absec + lsec)

        # CDからABへ
        dfs(a, b, sec + cdsec + lsec)

        used.remove(i)

dfs(0, 0, 0)
print(ans)