import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
T = input().strip()

A = []

for _ in range(N):
    S = input().strip()
    v = int(''.join(
        '1' if s == t else '0'
        for s, t in zip(S, T)
    ), 2)
    A.append(v)

Q = int(input())

# 座標圧縮用の値を収集
vals = set(A)
tmp = A.copy()
queries = []

for _ in range(Q):
    i, j = map(int, input().split())
    i -= 1
    j -= 1

    tmp[i] ^= 1 << (K - 1 - j)
    vals.add(tmp[i])
    queries.append((i, tmp[i]))

# 座標圧縮
vals = sorted(vals)
idx = {v: i + 1 for i, v in enumerate(vals)}
print(vals)
print(idx)


L = len(vals)
bit = [0] * (L + 1)

def add(i, x):
    while i <= L:
        bit[i] += x
        i += i & -i

def prefix_sum(i):
    s = 0
    while i > 0:
        s += bit[i]
        i -= i & -i
    return s

# 初期状態を登録
for a in A:
    add(idx[a], 1)

# クエリ処理
for i, v in queries:
    add(idx[A[i]], -1)
    A[i] = v
    add(idx[v], 1)

    # 自分以上の順位の人数
    cnt = N - prefix_sum(idx[v] - 1)

    print("Yes" if v != 0 and cnt <= M else "No")