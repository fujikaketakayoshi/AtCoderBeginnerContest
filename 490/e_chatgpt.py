import sys
from collections import deque

input = sys.stdin.readline

N, K = map(int, input().split())
A = list(map(int, input().split()))

q = deque()  # [開始位置, 回数]
active = 0   # 現在の列まで延長しているまとめ買いの回数
ans = 0

for i, a in enumerate(A):
    # 長さがKを超えるものは延長できない
    while q and q[0][0] <= i - K:
        _, count = q.popleft()
        active -= count

    # 多すぎる場合、古いものから終了する
    while active > a:
        remove = min(active - a, q[0][1])

        q[0][1] -= remove
        active -= remove

        if q[0][1] == 0:
            q.popleft()

    # 足りない分だけ、この列から新しく開始する
    if active < a:
        add = a - active
        q.append([i, add])
        active += add
        ans += add

    print(f"i={i}, a={a}, active={active}, q={list(q)}, ans={ans}")
print(ans)