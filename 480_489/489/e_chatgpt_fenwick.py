import sys
input = sys.stdin.readline

N, M = map(int, input().split())

points = []
queries = []

for _ in range(N):
    S, L = map(int, input().split())
    E = S + L - 1

    points.append((S, E))
    points.append((S + M, E + M))

    queries.append((E + 1, S + M - 1))

# print(points)
# print(queries)

points.sort()
queries.sort()

print(points)
print(queries)


# Fenwick Tree
size = 3 * M
bit = [0] * (size + 1)

def add(i, x):
    while i <= size:
        bit[i] += x
        i += i & -i

def prefix_sum(i):
    res = 0
    while i > 0:
        res += bit[i]
        i -= i & -i
    return res

ans = 0
p = 0

for left, right in queries:

    # 開始位置がleft以下の区間を追加
    while p < len(points) and points[p][0] <= left:
        s, e = points[p]
        add(e, 1)
        p += 1
    # print(p, left, [
    #   prefix_sum(i) - prefix_sum(i - 1)
    #   for i in range(1, size + 1)
    # ])
    # 終了位置がright以上の区間を数える
    ans += p - prefix_sum(right - 1)

# 同じ組み合わせを2回数えている
print(ans // 2)