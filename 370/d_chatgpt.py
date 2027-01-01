import sys
from sortedcontainers import SortedList

input = sys.stdin.readline

H, W, Q = map(int, input().split())

# rows[r]：r行目に残っている壁の列番号
rows = [SortedList(range(W)) for _ in range(H)]

# cols[c]：c列目に残っている壁の行番号
cols = [SortedList(range(H)) for _ in range(W)]

ans = H * W


def destroy(r, c):
    global ans
    rows[r].remove(c)
    cols[c].remove(r)
    ans -= 1


for _ in range(Q):
    R, C = map(int, input().split())
    # print(R, C)
    R -= 1
    C -= 1

    row = rows[R]
    col = cols[C]

    if C in row:
        # print('#:', R, C)
        destroy(R, C)
        continue

    # 削除前に、上下左右の壁を確定する
    targets = []

    i = row.bisect_left(C)
    # print('.row:', row, C, i)

    if i > 0:
        targets.append((R, row[i - 1]))  # 左
    if i < len(row):
        targets.append((R, row[i]))      # 右

    j = col.bisect_left(R)
    # print('.col:', col, R, j)

    if j > 0:
        targets.append((col[j - 1], C))  # 上
    if j < len(col):
        targets.append((col[j], C))      # 下
    
    # print('.:', targets)
    for r, c in targets:
        destroy(r, c)

print(ans)