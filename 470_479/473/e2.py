import sys
input = sys.stdin.readline

N, K = map(int, input().split())
A = list(map(int, input().split()))
# print(N, K, A)

# print(modA)
premodA = [0] * (N + 1)
for i in range(N):
  premodA[i + 1] = (premodA[i] + A[i]) % K

# print(premodA)
cnt = set()
ans = 0
for pma in premodA:
  if pma in cnt:
    ans += 1
    cnt.clear()
  cnt.add(pma)

print(ans)
  