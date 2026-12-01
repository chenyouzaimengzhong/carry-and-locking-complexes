"""重算《長度限制的路徑缺失複形之持續同調》中的數值例子。

用法：
  python3 locking_examples.py verify            # 跑全部檢查
  python3 locking_examples.py verify --offline  # 略過需要下載 Sioux Falls 資料的檢查

檢查項目：
  1. 七個變數的例子：一維條碼恰為 [2, 3)。
  2. Sioux Falls 13 號至 14 號節點：出口／入口最短時間表、一維條碼 [17, 27)，
     以及 A 的時間改為 2 後條碼縮為 [17, 25)。
  3. 相同可靠度曲線的兩座路網：面數向量相同，邊界矩陣秩與同調不同。

同調一律用 F_2 係數。Sioux Falls 資料取自 Transportation Networks for Research
（https://github.com/bstabler/TransportationNetworks），第一次執行時下載並存到 data/。
"""
import heapq
import itertools
import sys
import urllib.request
from pathlib import Path

INF = float("inf")


# ---------- F_2 上的持續同調（標準欄消去） ----------

def persistence(births):
    """births: {frozenset 面: 出生值}，須對子面封閉。回傳 {維度: [(出生, 死亡)]}。"""
    order = sorted(births, key=lambda f: (births[f], len(f), sorted(f)))
    index = {f: i for i, f in enumerate(order)}
    columns = []
    for f in order:
        col = set()
        if len(f) > 1:
            for v in f:
                col.add(index[f - {v}])
        columns.append(col)
    low_owner = {}
    pivot_of = [None] * len(order)
    for j, col in enumerate(columns):
        while col:
            low = max(col)
            if low not in low_owner:
                low_owner[low] = j
                pivot_of[j] = low
                break
            col ^= columns[low_owner[low]]
    bars = {}
    killed = set(low_owner)
    for j, f in enumerate(order):
        if not f:
            continue
        dim = len(f) - 1
        if pivot_of[j] is not None:
            i = pivot_of[j]
            b, d = births[order[i]], births[f]
            if b < d:
                bars.setdefault(len(order[i]) - 1, []).append((b, d))
        elif j not in killed:
            bars.setdefault(dim, []).append((births[f], INF))
    return {k: sorted(v) for k, v in bars.items()}


def complex_from_cost(labels, cost):
    """把每個子集合的最低成本當出生值；不可行（INF）的集合不收。"""
    births = {}
    for r in range(len(labels) + 1):
        for S in itertools.combinations(labels, r):
            c = cost(frozenset(S))
            if c < INF:
                births[frozenset(S)] = c
    return births


def reduced_h1(births):
    return [bar for bar in persistence(births).get(1, [])]


# ---------- 1. 七個變數的例子 ----------

def seven_variable_example():
    # 變數順序 x1 x2 x3 x4 u v w，方程在 F_2 上。
    def solutions():
        for x in itertools.product((0, 1), repeat=7):
            x1, x2, x3, x4, u, v, w = x
            if (x1 + x3 + u) % 2 == 1 and (x2 + x4 + u) % 2 == 1 and u == v == w:
                yield x

    sols = list(solutions())

    def cost(S):
        best = INF
        for x in sols:
            if all(x[i - 1] == 0 for i in S):
                best = min(best, sum(x))
        return best

    births = complex_from_cost([1, 2, 3, 4], cost)
    bars = reduced_h1(births)
    assert bars == [(2, 3)], bars
    print("七個變數的例子：H1 條碼 =", bars, "✓")


# ---------- 2. Sioux Falls ----------

SIOUX_URL = ("https://raw.githubusercontent.com/bstabler/TransportationNetworks/"
             "master/SiouxFalls/SiouxFalls_net.tntp")


def load_sioux():
    path = Path(__file__).with_name("data") / "SiouxFalls_net.tntp"
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        urllib.request.urlretrieve(SIOUX_URL, path)
    weights = {}
    started = False
    for line in path.read_text().splitlines():
        if line.startswith("~"):
            started = True
            continue
        parts = line.split()
        if not started or len(parts) < 6:
            continue
        a, b, fft = int(parts[0]), int(parts[1]), float(parts[4])
        key = frozenset((a, b))
        if key in weights:
            assert weights[key] == fft, "兩個方向的自由流時間不同"
        weights[key] = fft
    return weights


def shortest(weights, s, t, removed):
    adj = {}
    for e, w in weights.items():
        if e in removed:
            continue
        a, b = tuple(e)
        adj.setdefault(a, []).append((b, w))
        adj.setdefault(b, []).append((a, w))
    dist = {s: 0}
    heap = [(0, s)]
    while heap:
        d, u = heapq.heappop(heap)
        if u == t:
            return d
        if d > dist[u]:
            continue
        for v, w in adj.get(u, []):
            if d + w < dist.get(v, INF):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return INF


def sioux_falls():
    weights = load_sioux()
    assert len(weights) == 38, len(weights)
    s, t = 13, 14
    E = {"A": frozenset((11, 14)), "B": frozenset((13, 12)), "C": frozenset((13, 24)),
         "D": frozenset((15, 14)), "E": frozenset((23, 14))}
    assert all(e in weights for e in E.values())
    assert frozenset((s, t)) not in weights

    def run(w):
        table = {}
        for a in "BC":
            for b in "ADE":
                others = {E[x] for x in "ABCDE" if x not in (a, b)}
                table[a, b] = shortest(w, s, t, others)
        births = complex_from_cost(list("ABCDE"),
                                   lambda S: shortest(w, s, t, {E[x] for x in S}))
        return table, reduced_h1(births)

    table, bars = run(weights)
    expected = {("B", "A"): 13, ("B", "D"): 25, ("B", "E"): 31,
                ("C", "A"): 27, ("C", "D"): 17, ("C", "E"): 10}
    assert table == expected, table
    assert bars == [(17, 27)], bars
    print("Sioux Falls：最短時間表相符，H1 條碼 =", bars, "✓")

    modified = dict(weights)
    modified[E["A"]] = 2
    _, bars2 = run(modified)
    assert bars2 == [(17, 25)], bars2
    print("Sioux Falls（A 改為 2）：H1 條碼 =", bars2, "✓")


# ---------- 3. 相同可靠度曲線、不同同調 ----------

def rank_f2(rows):
    rows = [r for r in rows if r]
    rank = 0
    pivots = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in pivots:
                r ^= pivots[h]
            else:
                pivots[h] = r
                rank += 1
                break
    return rank


def reliability_pair():
    M1 = [[0, 1, 1, 1], [1, 0, 0, 1], [1, 0, 1, 0], [1, 1, 0, 0]]
    M2 = [[1, 0, 1, 1], [0, 1, 0, 1], [1, 0, 1, 0], [1, 1, 0, 0]]
    # 標籤 0..3 是起點到左端 i 的邊，4..7 是右端 j 到終點的邊。
    results = []
    for M in (M1, M2):
        faces = [frozenset(S) for r in range(9) for S in itertools.combinations(range(8), r)
                 if any(M[i][j] and i not in S and 4 + j not in S
                        for i in range(4) for j in range(4))]
        f = [sum(1 for F in faces if len(F) == j) for j in range(9)]
        by_dim = {}
        for F in faces:
            by_dim.setdefault(len(F) - 1, []).append(F)
        idx = {d: {F: k for k, F in enumerate(sorted(L, key=sorted))} for d, L in by_dim.items()}
        ranks = []
        for d in range(1, 6):
            rows = []
            for F in by_dim.get(d, []):
                r = 0
                for v in F:
                    r |= 1 << idx[d - 1][F - {v}]
                rows.append(r)
            ranks.append(rank_f2(rows))
        betti = []
        for d in range(1, 6):
            n_d = len(by_dim.get(d, []))
            rk_in = ranks[d - 1]
            rk_out = ranks[d] if d < 5 else 0
            betti.append(n_d - rk_in - rk_out)
        results.append((f, ranks, betti))
    (f1, r1, b1), (f2, r2, b2) = results
    assert f1 == f2 == [1, 8, 28, 56, 68, 42, 9, 0, 0], (f1, f2)
    assert r1 == [7, 21, 35, 32, 9] and r2 == [7, 21, 35, 33, 9], (r1, r2)
    assert b1[2] == 1 and b1[3] == 1 and sum(b1) == 2 and sum(b2) == 0, (b1, b2)
    print("可靠度反例：面數相同", f1, "；秩", r1, "vs", r2, "；β3=β4=1 vs 全為 0 ✓")


def main():
    if len(sys.argv) < 2 or sys.argv[1] != "verify":
        print(__doc__)
        return
    seven_variable_example()
    if "--offline" not in sys.argv:
        sioux_falls()
    reliability_pair()
    print("全部檢查通過。")


if __name__ == "__main__":
    main()
