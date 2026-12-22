import sys
input = sys.stdin.readline

N, M = map(int, input().split())

S = [tuple(map(int, input().split())) for _ in range(N)]
T = [tuple(map(int, input().split())) for _ in range(M)]

S.sort()
T.sort()
setT = set(T)

kr1 = T[0][0] - S[0][0]
kc1 = T[0][1] - S[0][1]

ansT = {(sr + kr1, sc + kc1) for sr, sc in S}

if ansT == setT:
    print(1)
    print(kr1, kc1)
    exit()

kr2 = T[-1][0] - S[-1][0]
kc2 = T[-1][1] - S[-1][1]

ans2T = {(sr + kr2, sc + kc2) for sr, sc in S}

if ansT | ans2T == setT:
    print(2)
    print(kr1, kc1)
    print(kr2, kc2)
else:
    print(-1)