"""進位複形的計算工具。

K_k(A, p)：A 的子集 S，使 v_p(多項式係數 (ΣS; S)) ≤ k。
v_p 由 Legendre 公式計算：(Σ s_p(a) - s_p(ΣS)) / (p-1)，s_p 為 p 進位數字和，
等於在 p 進位下把 S 的元素相加時發生的進位總數（Kummer）。
約化 Betti 數以 F_2 係數計算。

用法：
  python3 carry_complex.py table p N K      # A = {1..n}, n = 2..N, k = 0..K
  python3 carry_complex.py wilf M           # p = 2, A = {1..2^m - 1}, m = 2..M
"""
import sys
from functools import lru_cache
import numpy as np


def digit_sum(n, p):
    t = 0
    while n:
        t += n % p
        n //= p
    return t


def carries(S, p):
    """v_p of the multinomial coefficient (sum S; S) = number of carries."""
    return (sum(digit_sum(x, p) for x in S) - digit_sum(sum(S), p)) // (p - 1)


def complex_k(A, p, k):
    """All nonempty faces of K_k(A, p), as index tuples. Uses downward closure."""
    n = len(A)
    cur = [(i,) for i in range(n)]
    faces = list(cur)
    while cur:
        nxt = set()
        for f in cur:
            for j in range(f[-1] + 1, n):
                g = f + (j,)
                if carries([A[i] for i in g], p) <= k:
                    nxt.add(g)
        cur = sorted(nxt)
        faces += cur
    return faces


def rank_gf2(M):
    M = M.copy()
    r = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0:
            continue
        i = piv[0] + r
        if i != r:
            M[[r, i]] = M[[i, r]]
        for j in np.nonzero(M[:, c])[0]:
            if j != r:
                M[j] ^= M[r]
        r += 1
        if r == rows:
            break
    return r


def reduced_betti(faces):
    byd = {}
    for f in faces:
        byd.setdefault(len(f) - 1, []).append(f)
    top = max(byd)
    idx = {d: {f: i for i, f in enumerate(byd[d])} for d in byd}
    rk = {}
    for d in range(1, top + 1):
        B = np.zeros((len(byd[d - 1]), len(byd[d])), dtype=np.uint8)
        for j, f in enumerate(byd[d]):
            for t in range(len(f)):
                B[idx[d - 1][f[:t] + f[t + 1:]], j] = 1
        rk[d] = rank_gf2(B)
    b = [len(byd[d]) - rk.get(d, 0) - rk.get(d + 1, 0) for d in range(top + 1)]
    b[0] -= 1
    return b


def stirling2(n, k):
    @lru_cache(None)
    def S(n, k):
        if n == k:
            return 1
        if k == 0 or k > n:
            return 0
        return k * S(n - 1, k) + S(n - 1, k - 1)
    return S(n, k)


def main():
    if sys.argv[1] == "table":
        p, N, K = map(int, sys.argv[2:5])
        for n in range(2, N + 1):
            row = []
            for k in range(K + 1):
                F = complex_k(list(range(1, n + 1)), p, k)
                b = reduced_betti(F)
                row.append((k, len(F), {i: x for i, x in enumerate(b) if x}))
            print(n, row, flush=True)
    elif sys.argv[1] == "wilf":
        M = int(sys.argv[2])
        for m in range(2, M + 1):
            n = 2 ** m - 1
            F = complex_k(list(range(1, n + 1)), 2, 0)
            b = reduced_betti(F)
            chi = sum((-1) ** i * x for i, x in enumerate(b))
            cb = sum((-1) ** k * stirling2(m + 1, k) for k in range(m + 2))
            print(f"m={m} n={n} faces={len(F)} betti={ {i: x for i, x in enumerate(b) if x} } "
                  f"chi~={chi} B~(m+1)={cb}", flush=True)


if __name__ == "__main__":
    main()
