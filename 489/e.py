import sys
input = sys.stdin.readline
from collections import Counter

N, M = map(int, input().split())
print(N, M)

LS = []
nSs = []
nEs = []
for _ in range(N):
  S, L = map(int, input().split())
  E = (S + L - 1)
  nS = (E + 1) % M if (E + 1) % M else E + 1
  nE = S - 1 if S - 1 else M
  LS.append((L, S, E, nS, nE))
  nSs.append(S)
  nSs.append(S + M)
  nEs.append(E)
  nEs.append(E + M)

LS.sort()
print(LS)

print(nSs)
print(nEs)
# L, S = LS[0]
