import sys
input = sys.stdin.readline


N = int(input())
H = list(map(int, input().split()))

ans = [0] * N
stack = []

for i in range(N - 1, -1, -1):
    ans[i] = len(stack)

    while stack and stack[-1] < H[i]:
        stack.pop()

    stack.append(H[i])

print(*ans)