import sys
input = sys.stdin.readline

N, K = map(int, input().split())
A = list(map(int, input().split()))

cnt = {0}
pma = 0
ans = 0

for a in A:
    pma = (pma + a) % K

    if pma in cnt:
        ans += 1
        cnt.clear()

    cnt.add(pma)

print(ans)