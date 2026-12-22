"""
Speed is only half the question. The other half is whether the cheap curvature
still finds the bottleneck.

Compares, on graphs with a planted bottleneck:
  Tarjan bridges | plain Forman | augmented Forman | exact Ollivier | edge betweenness
on BOTH runtime AND detection quality, then tests a Forman -> Ollivier cascade.
"""
import time
import numpy as np
import networkx as nx
from scipy.optimize import linprog


# ------------------------------------------------------------------ Ollivier
def w1(mx, px, my, py, dist):
    n, m = len(mx), len(my)
    cost = np.array([[dist[u][v] for v in my] for u in mx], dtype=float).ravel()
    A, b = [], []
    for i in range(n):
        r = np.zeros(n * m); r[i * m:(i + 1) * m] = 1; A.append(r); b.append(px[i])
    for j in range(m):
        r = np.zeros(n * m); r[j::m] = 1; A.append(r); b.append(py[j])
    return linprog(cost, A_eq=np.array(A), b_eq=np.array(b),
                   bounds=(0, None), method="highs").fun


def orc_edge(G, x, y, dist):
    a, b_ = list(G.neighbors(x)), list(G.neighbors(y))
    return 1.0 - w1(a, np.full(len(a), 1/len(a)),
                    b_, np.full(len(b_), 1/len(b_)), dist) / dist[x][y]


# ------------------------------------------------------------------- Forman
def forman_plain(G, u, v):
    """Unaugmented Forman-Ricci for an unweighted graph."""
    return 4 - G.degree(u) - G.degree(v)


def forman_aug(G, u, v):
    """Triangle-corrected (augmented) Forman-Ricci, one common variant."""
    tri = len(set(G.neighbors(u)) & set(G.neighbors(v)))
    return 4 - G.degree(u) - G.degree(v) + 3 * tri


# -------------------------------------------------------------- test graphs
def planted(n_per, n_bridges, p=0.25, seed=0):
    rng = np.random.default_rng(seed)
    G = nx.Graph()
    A = list(range(n_per)); B = list(range(n_per, 2 * n_per))
    for block in (A, B):
        for i in block:
            for j in block:
                if i < j and rng.random() < p:
                    G.add_edge(i, j)
        for i, j in zip(block, block[1:]):
            G.add_edge(i, j)
    for k in range(n_bridges):
        G.add_edge(A[k], B[k])
    return G, [(A[k], B[k]) for k in range(n_bridges)]


def rank_of(scores, targets, reverse=False):
    """Rank of the best-placed target edge (1 = most extreme). Low is good."""
    order = sorted(scores.items(), key=lambda t: t[1], reverse=reverse)
    pos = {frozenset(e): i + 1 for i, (e, _) in enumerate(order)}
    return min(pos[frozenset(t)] for t in targets)


print("=" * 86)
print("PART A - speed AND accuracy on planted bottlenecks (dense communities)")
print("  'rank' = position of the planted bridge in that method's ranking; 1 is perfect")
print("=" * 86)
header = (f"{'n':>5} {'E':>6} | {'Tarjan':>8} | {'Forman':>8} {'rank':>5} | "
          f"{'Forman+':>8} {'rank':>5} | {'Ollivier':>9} {'rank':>5} | "
          f"{'betw':>8} {'rank':>5}")
print(header)
for n_per in (50, 100, 150):
    G, planted_edges = planted(n_per, 1, seed=11)
    E = G.number_of_edges()

    t0 = time.perf_counter(); list(nx.bridges(G)); t_tar = time.perf_counter() - t0

    t0 = time.perf_counter()
    fp = {e: forman_plain(G, *e) for e in G.edges()}
    t_fp = time.perf_counter() - t0

    t0 = time.perf_counter()
    fa = {e: forman_aug(G, *e) for e in G.edges()}
    t_fa = time.perf_counter() - t0

    t0 = time.perf_counter()
    dist = dict(nx.all_pairs_shortest_path_length(G))
    orc = {e: orc_edge(G, e[0], e[1], dist) for e in G.edges()}
    t_orc = time.perf_counter() - t0

    t0 = time.perf_counter()
    bt = nx.edge_betweenness_centrality(G)
    t_bt = time.perf_counter() - t0

    print(f"{2*n_per:>5} {E:>6} | {t_tar:>8.4f} | "
          f"{t_fp:>8.4f} {rank_of(fp, planted_edges):>5} | "
          f"{t_fa:>8.4f} {rank_of(fa, planted_edges):>5} | "
          f"{t_orc:>9.4f} {rank_of(orc, planted_edges):>5} | "
          f"{t_bt:>8.4f} {rank_of(bt, planted_edges, reverse=True):>5}")

print()
print("=" * 86)
print("PART B - is plain Forman just a degree statistic?")
print("=" * 86)
G, pe = planted(100, 1, seed=12)
fp = {e: forman_plain(G, *e) for e in G.edges()}
fa = {e: forman_aug(G, *e) for e in G.edges()}
dist = dict(nx.all_pairs_shortest_path_length(G))
orc = {e: orc_edge(G, e[0], e[1], dist) for e in G.edges()}
degsum = {e: -(G.degree(e[0]) + G.degree(e[1])) for e in G.edges()}
ks = np.array([orc[e] for e in G.edges()])
print(f"  corr(plain Forman, -degree sum) = "
      f"{np.corrcoef([fp[e] for e in G.edges()], [degsum[e] for e in G.edges()])[0,1]:+.4f}"
      "   <- plain Forman IS the degree sum, up to a constant")
print(f"  corr(plain Forman, Ollivier)    = "
      f"{np.corrcoef([fp[e] for e in G.edges()], ks)[0,1]:+.4f}")
print(f"  corr(aug.  Forman, Ollivier)    = "
      f"{np.corrcoef([fa[e] for e in G.edges()], ks)[0,1]:+.4f}")

print()
print("=" * 86)
print("PART C - cascade: augmented Forman screens, exact Ollivier confirms")
print("=" * 86)
K = 5
for n_per in (50, 100, 150):
    G, pe = planted(n_per, 2, seed=13)
    edges = list(G.edges())
    dist = dict(nx.all_pairs_shortest_path_length(G))

    t0 = time.perf_counter()
    exact = {e: orc_edge(G, e[0], e[1], dist) for e in edges}
    t_full = time.perf_counter() - t0

    for frac in (0.05, 0.10):
        t0 = time.perf_counter()
        fa = {e: forman_aug(G, *e) for e in edges}
        m = max(K, int(frac * len(edges)))
        cand = sorted(edges, key=lambda e: fa[e])[:m]
        vals = {e: orc_edge(G, e[0], e[1], dist) for e in cand}
        t_casc = time.perf_counter() - t0

        true_b = {frozenset(e) for e, _ in sorted(exact.items(), key=lambda t: t[1])[:K]}
        got_b = {frozenset(e) for e, _ in sorted(vals.items(), key=lambda t: t[1])[:K]}
        print(f"n={2*n_per:<4} E={len(edges):<5} screen={int(frac*100):>2}%  "
              f"OT solves {m:>4}  {t_full:>7.2f}s -> {t_casc:>6.2f}s "
              f"({t_full/t_casc:>5.1f}x)  exact bottom-{K} recovered: {true_b == got_b}  "
              f"planted found: {all(frozenset(p) in true_b for p in pe)}")
