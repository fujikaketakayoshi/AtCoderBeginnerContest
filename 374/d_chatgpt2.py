import sys
input = sys.stdin.readline
from itertools import permutations
import math

N, S, T = map(int, input().split())

lines = []
for _ in range(N):
    A, B, C, D = map(int, input().split())
    lines.append((A, B, C, D))

ans = float('INF')

for order in permutations(range(N)):
    for bit in range(1 << N):
        x, y = 0, 0
        sec = 0

        for j, i in enumerate(order):
            a, b, c, d = lines[i]

            ldis = math.sqrt((a - c) ** 2 + (b - d) ** 2)
            lsec = ldis / T

            if bit & (1 << (N - 1 - j)):
                # CD開始
                dis = math.sqrt((c - x) ** 2 + (d - y) ** 2)
                sec += dis / S + lsec
                x, y = a, b
            else:
                # AB開始
                dis = math.sqrt((a - x) ** 2 + (b - y) ** 2)
                sec += dis / S + lsec
                x, y = c, d

        ans = min(ans, sec)

print(ans)