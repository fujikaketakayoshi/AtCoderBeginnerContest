import sys
input = sys.stdin.readline

N = int(input())
S = input().strip()
# print(N, S)

one_num = S.count('1')

pre = [0] * (N + 1)
for i, c in enumerate(S):
  pre[i + 1] = pre[i] + int(c)

cnt = 0
for i in range(N - one_num + 1):
  cnt = max(cnt, pre[i + one_num] - pre[i])

print(one_num - cnt)