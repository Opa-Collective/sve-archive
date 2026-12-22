"""Follow-up: (a) sparse graphs, where the asymptotics should favour curvature;
(b) a triangle-count screen instead of the Jost-Liu bound;
(c) the true range of Ollivier curvature under the alpha=0 convention."""
import time
import numpy as np
import networkx as nx
from scipy.optimize import linprog


def w1(mx, px, my, py, dist):
    n, m = len(mx), len(my)
    cost = np.array([[dist[u][v] for v in my] for u in mx], dtype=float).ravel()
    A, b = [], []
    for i in range(n):
        r = np.zeros(n*m); r[i*m:(i+1)*m] = 1; A.append(r); b.append(px[i])
    for j in range(m):
        r = np.zeros(n*m); r[j::m] = 1; A.append(r); b.append(py[j])
    return linprog(cost, A_eq=np.array(A), b_eq=np.array(b),
                   bounds=(0, None), method="highs").fun


def orc_edge(G, x, y, dist):
    a, b_ = list(G.neighbors(x)), list(G.neighbors(y))
    return 1.0 - w1(a, np.full(len(a), 1/len(a)),
                    b_, np.full(len(b_), 1/len(b_)), dist) / dist[x][y]


def sparse_planted(n_per, deg, n_bridges, seed=0):
    """Two sparse communities (ring lattice + random rewiring) joined by bridges."""
    rng = np.random.default_rng(seed)
    G = nx.Graph()
    for off in (0, n_per):
        H = nx.watts_strogatz_graph(n_per, deg, 0.1, seed=int(rng.integers(1e6)))
        G.add_edges_from((u + off, v + off) for u, v in H.edges())
    for k in range(n_bridges):
        G.add_edge(k, n_per + k)
    return G, [(k, n_per + k) for k in range(n_bridges)]


print("=" * 78)
print("(a) SPARSE graphs (bounded degree) - where the asymptotics should favour curvature")
print("=" * 78)
print(f"{'n':>6} {'E':>7} {'avg deg':>8} {'Tarjan(s)':>10} {'e-betw(s)':>11} "
      f"{'Ollivier(s)':>12} {'O/betw':>8}")
for n_per in (100, 250, 500, 1000):
    G, _ = sparse_planted(n_per, 6, 2, seed=7)
    t0 = time.perf_counter(); list(nx.bridges(G)); t_tar = time.perf_counter()-t0
    t0 = time.perf_counter(); nx.edge_betweenness_centrality(G)
    t_bet = time.perf_counter()-t0
    t0 = time.perf_counter()
    dist = dict(nx.all_pairs_shortest_path_length(G))
    for e in G.edges():
        orc_edge(G, e[0], e[1], dist)
    t_orc = time.perf_counter()-t0
    d = 2*G.number_of_edges()/G.number_of_nodes()
    print(f"{G.number_of_nodes():>6} {G.number_of_edges():>7} {d:>8.1f} "
          f"{t_tar:>10.4f} {t_bet:>11.4f} {t_orc:>12.4f} {t_orc/t_bet:>7.2f}x")

print()
print("=" * 78)
print("(b) TRIANGLE screen: exact OT only for edges with few common neighbours")
print("=" * 78)
for n_per, deg in ((100, 8), (250, 8), (500, 8)):
    G, planted = sparse_planted(n_per, deg, 2, seed=8)
    dist = dict(nx.all_pairs_shortest_path_length(G))
    edges = list(G.edges())

    t0 = time.perf_counter()
    exact = {e: orc_edge(G, e[0], e[1], dist) for e in edges}
    t_full = time.perf_counter()-t0

    K = 5
    t0 = time.perf_counter()
    tri = {e: len(set(G.neighbors(e[0])) & set(G.neighbors(e[1]))) for e in edges}
    thr = 1                      # keep only edges with <= 1 common neighbour
    cand = [e for e in edges if tri[e] <= thr]
    vals = {e: orc_edge(G, e[0], e[1], dist) for e in cand}
    t_screen = time.perf_counter()-t0

    true_bottom = {frozenset(e) for e, _ in
                   sorted(exact.items(), key=lambda t: t[1])[:K]}
    got_bottom = {frozenset(e) for e, _ in
                  sorted(vals.items(), key=lambda t: t[1])[:K]} if len(vals) >= K else set()
    print(f"n={G.number_of_nodes():<5} E={len(edges):<5} "
          f"OT solves {len(cand):>4}/{len(edges):<5} ({100*len(cand)/len(edges):>4.1f}%)  "
          f"{t_full:.2f}s -> {t_screen:.2f}s ({t_full/t_screen:>4.1f}x)  "
          f"bottom-{K} identical: {true_bottom == got_bottom}  "
          f"planted found: {all(frozenset(p) in true_bottom for p in planted)}")

print()
print("=" * 78)
print("(c) RANGE of Ollivier curvature under this convention (alpha=0, uniform)")
print("=" * 78)
allv = []
for n_per, deg, nb in ((60, 4, 1), (60, 6, 2), (100, 4, 1)):
    G, _ = sparse_planted(n_per, deg, nb, seed=9)
    dist = dict(nx.all_pairs_shortest_path_length(G))
    allv += [orc_edge(G, e[0], e[1], dist) for e in G.edges()]
allv = np.array(allv)
print(f"  observed min = {allv.min():+.4f}   observed max = {allv.max():+.4f}")
print("  theory: any neighbour of x reaches any neighbour of y in <= 3 hops")
print("  (u -> x -> y -> v), so W1 <= 3 and kappa = 1 - W1 >= -2.")
print(f"  => the admissible range is [-2, 1], NOT [-1, 1]:"
      f" values below -1 are normal ({int((allv < -1).sum())} of {len(allv)} here).")
