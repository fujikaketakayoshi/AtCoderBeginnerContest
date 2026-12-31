import sys
from functools import cache

input = sys.stdin.readline
sys.setrecursionlimit(10000)

N, L = map(int, input().split())
A = list(map(int, input().split()))


@cache
def dfs(life, n, k):
    # life：残りライフ
    # n：2枚とも未知の種類数
    # k：片方だけ既知の種類数
    # 戻り値：この状態から今後取れるペア数の期待値

    if life == 0:
        return 0.0

    # 未知カードはすべて、既知カードの相方なので全部取れる
    if n == 0:
        return float(k)

    unknown = 2 * n + k
    expected = 0.0

    # ① 1枚目の相方が既知 → 1ペア取る
    if k > 0:
        probability = k / unknown
        expected += probability * (1 + dfs(life, n, k - 1))

    # ここからは、1枚目が「2枚とも未知の種類」
    first_probability = 2 * n / unknown

    # ② 2枚目が1枚目の相方 → 1ペア取る
    probability = first_probability * (1 / (unknown - 1))
    expected += probability * (1 + dfs(life, n - 1, k))

    # ③ 2枚目も別の「2枚とも未知の種類」→ 失敗
    if n >= 2:
        probability = first_probability * ((2 * n - 2) / (unknown - 1))
        expected += probability * dfs(life - 1, n - 2, k + 2)

    # ④ 2枚目の相方が既知 → 失敗後、ライフが残れば回収
    if k > 0 and life >= 2:
        probability = first_probability * (k / (unknown - 1))
        expected += probability * (1 + dfs(life - 1, n - 1, k))

    return expected


expected_pairs = dfs(L, N, 0)
answer = expected_pairs * sum(A) / N
print(f"{answer:.10f}")