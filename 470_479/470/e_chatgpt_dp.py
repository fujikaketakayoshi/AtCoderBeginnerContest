import sys
input = sys.stdin.readline

N, L = map(int, input().split())
A = list(map(int, input().split()))

# prev[n][k]：ライフが1つ少ないときの期待値
# 最初はライフ0なので、すべて0
prev = [[0.0] * (N + 1) for _ in range(N + 1)]
print(prev)

for life in range(1, L + 1):
    curr = [[0.0] * (N + 1) for _ in range(N + 1)]

    # 両方未知の種類がなければ、残りkペアは全部取れる
    for k in range(N + 1):
        curr[0][k] = float(k)

    for n in range(1, N + 1):
        for k in range(N - n + 1):
            unknown = 2 * n + k
            expected = 0.0

            # ① 1枚目の相方が既知：そのまま1ペア取る
            if k > 0:
                probability = k / unknown
                expected += probability * (1 + curr[n][k - 1])

            # ここからは、1枚目が「両方未知の種類」の場合
            first_probability = 2 * n / unknown

            # ② 2枚目が1枚目の相方：1ペア取る
            probability = first_probability / (unknown - 1)
            expected += probability * (1 + curr[n - 1][k])

            # ③ 2枚目も別の両方未知の種類：失敗し、既知が2種類増える
            if n >= 2:
                probability = (
                    first_probability * (2 * n - 2) / (unknown - 1)
                )
                expected += probability * prev[n - 2][k + 2]

            # ④ 2枚目の相方が既知：失敗後、ライフが残れば回収
            if k > 0 and life >= 2:
                probability = first_probability * k / (unknown - 1)
                expected += probability * (1 + prev[n - 1][k])

            curr[n][k] = expected
    print(curr)
    prev = curr

expected_pairs = prev[N][0]
answer = expected_pairs * sum(A) / N
print(f"{answer:.10f}")