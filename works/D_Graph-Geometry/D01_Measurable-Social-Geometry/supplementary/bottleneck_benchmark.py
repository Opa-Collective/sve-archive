"""
Bottleneck detection: curvature vs. classical baselines.

Measures, on graphs with a planted bottleneck:
  (1) does min-kappa find it?  does mean-kappa see it at all?
  (2) runtime of exact Ollivier-Ricci vs edge betweenness vs Tarjan bridge-finding
  (3) does a cheap combinatorial screen let us skip most exact OT solves
      while still returning the exact bottom-k?
"""
import time
import numpy as np
import networkx as nx
from scipy.optimize import linprog


# ---------------------------------------------------------------- W1 (exact)
def w1(mx, px, my, py, dist):
    n, m = len(mx), len(my)
    cost = np.array([[dist[u][v] for v in my] for u in mx], dtype=float).ravel()
    A, b = [], []
    for i in range(n):
        r = np.zeros(n * m); r[i * m:(i + 1) * m] = 1
        A.append(r); b.append(px[i])
    for j in range(m):
        r = np.zeros(n * m); r[j::m] = 1
        A.append(r); b.append(py[j])
    res = linprog(cost, A_eq=np.array(A), b_eq=np.array(b),
                  bounds=(0, None), method="highs")
    return res.fun


def orc_edge(G, x, y, dist):
    nx_, ny_ = list(G.neighbors(x)), list(G.neighbors(y))
    px = np.full(len(nx_), 1.0 / len(nx_))
    py = np.full(len(ny_), 1.0 / len(ny_))
    return 1.0 - w1(nx_, px, ny_, py, dist) / dist[x][y]


def orc_all(G):
    dist = dict(nx.all_pairs_shortest_path_length(G))
    return {e: orc_edge(G, e[0], e[1], dist) for e in G.edges()}, dist


# --------------------------------------------------- cheap combinatorial screen
def jost_liu_lower(G, x, y):
    """Jost-Liu style lower bound on Ollivier curvature: degrees + triangles only."""
    dx, dy = G.degree(x), G.degree(y)
    tri = len(set(G.neighbors(x)) & set(G.neighbors(y)))
    dmin, dmax = min(dx, dy), max(dx, dy)
    t1 = max(0.0, 1 - 1/dx - 1/dy - tri/dmin)
    t2 = max(0.0, 1 - 1/dx - 1/dy - tri/dmax)
    return -2*t1 - 2*t2 + tri/dmax


# ---------------------------------------------------------------- test graphs
def planted(n_per, n_bridges, seed=0):
    """Two dense communities joined by exactly n_bridges edges."""
    rng = np.random.default_rng(seed)
    G = nx.Graph()
    A = list(range(n_per)); B = list(range(n_per, 2*n_per))
    for block in (A, B):
        for i in block:
            for j in block:
                if i < j and rng.random() < 0.25:
                    G.add_edge(i, j)
    for c in (A, B):                       # keep each side connected
        for i, j in zip(c, c[1:]):
            G.add_edge(i, j)
    for k in range(n_bridges):
        G.add_edge(A[k], B[k])
    return G, [(A[k], B[k]) for k in range(n_bridges)]


print("=" * 74)
print("PART 1 - does the statistic find the planted bottleneck?")
print("=" * 74)
print(f"{'n':>5} {'bridges':>8} {'mean k':>9} {'min k':>8} "
      f"{'planted in bottom-k?':>22}")
for n_per in (25, 50):
    for nb in (1, 2, 3):
        G, planted_edges = planted(n_per, nb, seed=1)
        k, _ = orc_all(G)
        vals = np.array(list(k.values()))
        order = sorted(k.items(), key=lambda t: t[1])
        bottom = {frozenset(e) for e, _ in order[:nb]}
        hit = all(frozenset(e) in bottom for e in planted_edges)
        print(f"{2*n_per:>5} {nb:>8} {vals.mean():>+9.4f} {vals.min():>+8.4f} "
              f"{('YES' if hit else 'NO'):>22}")

print()
print("mean-kappa across bridge counts (same graph family, only the")
print("bottleneck count changes) - does the mean track fragility?")
for nb in (1, 2, 3, 4, 6):
    G, _ = planted(40, nb, seed=2)
    k, _ = orc_all(G)
    v = np.array(list(k.values()))
    print(f"  bridges={nb}:  mean={v.mean():+.4f}   min={v.min():+.4f}   "
          f"#(k<0)={int((v < 0).sum())}")

print()
print("=" * 74)
print("PART 2 - runtime, exact methods")
print("=" * 74)
print(f"{'n':>6} {'E':>7} {'Tarjan(s)':>11} {'e-betw(s)':>11} "
      f"{'Ollivier(s)':>12} {'ratio O/T':>10}")
for n_per in (25, 50, 100):
    G, _ = planted(n_per, 2, seed=3)
    t0 = time.perf_counter(); list(nx.bridges(G)); t_tar = time.perf_counter() - t0
    t0 = time.perf_counter(); nx.edge_betweenness_centrality(G)
    t_bet = time.perf_counter() - t0
    t0 = time.perf_counter(); orc_all(G); t_orc = time.perf_counter() - t0
    print(f"{G.number_of_nodes():>6} {G.number_of_edges():>7} {t_tar:>11.4f} "
          f"{t_bet:>11.4f} {t_orc:>12.4f} {t_orc/max(t_tar,1e-9):>10.0f}x")

print()
print("=" * 74)
print("PART 3 - two-stage screen: cheap bound first, exact OT only on candidates")
print("=" * 74)
for n_per in (25, 50, 100):
    G, _ = planted(n_per, 2, seed=4)
    dist = dict(nx.all_pairs_shortest_path_length(G))
    edges = list(G.edges())

    t0 = time.perf_counter()
    exact = {e: orc_edge(G, e[0], e[1], dist) for e in edges}
    t_full = time.perf_counter() - t0

    K = 5
    t0 = time.perf_counter()
    lb = {e: jost_liu_lower(G, *e) for e in edges}
    seeds = sorted(edges, key=lambda e: lb[e])[:K]
    seed_vals = sorted(orc_edge(G, *e, dist) for e in seeds)
    tau = seed_vals[-1]
    cand = [e for e in edges if lb[e] <= tau]
    vals = {e: orc_edge(G, e[0], e[1], dist) for e in cand}
    t_screen = time.perf_counter() - t0

    bound_ok = all(lb[e] <= exact[e] + 1e-9 for e in edges)
    true_bottom = [e for e, _ in sorted(exact.items(), key=lambda t: t[1])[:K]]
    got_bottom = [e for e, _ in sorted(vals.items(), key=lambda t: t[1])[:K]]
    same = {frozenset(e) for e in true_bottom} == {frozenset(e) for e in got_bottom}

    print(f"n={G.number_of_nodes():<4} E={len(edges):<5} "
          f"exact-OT solves: {len(cand)+K:>4}/{len(edges):<5} "
          f"({100*(len(cand)+K)/len(edges):>4.1f}%)  "
          f"time {t_full:.3f}s -> {t_screen:.3f}s "
          f"({t_full/t_screen:>4.1f}x)  bottom-{K} identical: {same}  "
          f"bound valid: {bound_ok}")
