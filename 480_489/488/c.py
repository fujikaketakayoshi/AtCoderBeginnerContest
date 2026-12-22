import sys
input = sys.stdin.readline
import math

N = int(input())
S = input().strip()
# print(N, S)

def run_length_encoding(seq):
    if not seq:
        return []

    res = []
    prev = seq[0]
    cnt = 1

    for x in seq[1:]:
        if x == prev:
            cnt += 1
        else:
            res.append((prev, cnt))
            prev = x
            cnt = 1

    res.append((prev, cnt))
    return res

rleS = run_length_encoding(S)
if rleS[0][0] == '0':
  rleS.pop(0)
if rleS[-1][0] == '0':
  rleS.pop()
# print(rleS)

tmp = []
for c, s in rleS:
  tmp.append(c * s)
S2 = ''.join(tmp)
# print(S2)
N2 = len(S2)

one_num = S2.count('1')
TL = '0' * (N2 - one_num) + '1' * one_num
TR = '1' * one_num + '0' * (N2 - one_num)
# print(TL)
# print(TR)

ans1 = 0
ans2 = 0
for i in range(N2 - one_num):
  if S2[i] == '1' and TL[i] == '0':
    ans1 += 1
  if S2[-i - 1] == '1' and TR[-i - 1] == '0':
    ans2 += 1

print(min(ans1, ans2))