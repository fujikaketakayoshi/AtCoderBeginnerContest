import sys
input = sys.stdin.readline
import math

N = int(input())
P = list(map(int, input().split()))
print(N, P)
pep = list(range(N))
room_pep = []
for i in range(N):
  room_pep.append({i})
print(pep)
print(room_pep)
for i in range(N):
  for j in range(N):
    room = pep[j]
    room_pep[room].discard(j)
    room_pep[P[room] - 1].add(j)
    pep[j] = P[room] - 1
  print(pep)
  print(room_pep)

ans = 0


for rp in room_pep:
  ans += math.comb(len(rp), 2)

print(ans)