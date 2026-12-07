import sys
input = sys.stdin.readline

S = input().strip()

L = [0] * 26
R = [0] * 26

for c in S:
    R[ord(c) - ord('A')] += 1

ans = 0

for c in S:
    idx = ord(c) - ord('A')

    R[idx] -= 1

    for i in range(26):
        ans += L[i] * R[i]

    L[idx] += 1

print(ans)