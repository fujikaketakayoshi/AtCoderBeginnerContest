import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
# print(N, Q)

S = input().strip()
# print(S)

def countABC(ss):
  cnt = 0
  for i in range(len(ss) - 2):
    if ss[i] + ss[i + 1] + ss[i + 2] == 'ABC':
      cnt += 1
  return cnt

Ss = list(S)
ans = countABC(Ss)
# print(ans)



for _ in range(Q):
  X, C = input().split()
  X = int(X) - 1
  # print(X, C)
  pre = countABC(Ss[max(0, X - 2):X + 3])
  Ss[X] = C
  aft = countABC(Ss[max(0, X - 2):X + 3])
  ans += -pre + aft
  print(ans)
