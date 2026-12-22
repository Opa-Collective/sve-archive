"""
Exact Ollivier-Ricci curvature on two small graphs, and closed-form Fisher-Rao
distances for Bernoulli behavioural distributions.

kappa(x,y) = 1 - W1(m_x, m_y) / d(x,y)
m_x = uniform measure on the neighbours of x (idleness alpha = 0)
W1 computed exactly as a linear program (transportation problem).
"""
import numpy as np
import networkx as nx
from scipy.optimize import linprog


def w1(G, mx_nodes, mx_p, my_nodes, my_p, dist):
    """Exact W1 between two discrete measures via LP."""
    n, m = len(mx_nodes), len(my_nodes)
    cost = np.array([[dist[u][v] for v in my_nodes] for u in mx_nodes]).ravel()
    # constraints: row sums = mx_p, column sums = my_p
    A_eq, b_eq = [], []
    for i in range(n):
        row = np.zeros(n * m)
        row[i * m:(i + 1) * m] = 1
        A_eq.append(row)
        b_eq.append(mx_p[i])
    for j in range(m):
        row = np.zeros(n * m)
        row[j::m] = 1
        A_eq.append(row)
        b_eq.append(my_p[j])
    res = linprog(cost, A_eq=np.array(A_eq), b_eq=np.array(b_eq),
                  bounds=(0, None), method="highs")
    assert res.success, res.message
    return res.fun


def ollivier_ricci(G):
    dist = dict(nx.all_pairs_shortest_path_length(G))
    out = {}
    for x, y in G.edges():
        nx_ = list(G.neighbors(x))
        ny_ = list(G.neighbors(y))
        px = np.full(len(nx_), 1.0 / len(nx_))
        py = np.full(len(ny_), 1.0 / len(ny_))
        out[(x, y)] = 1.0 - w1(G, nx_, px, ny_, py, dist) / dist[x][y]
    return out


def report(name, G):
    k = ollivier_ricci(G)
    vals = np.array(list(k.values()))
    print(f"\n=== {name} ===")
    print(f"nodes={G.number_of_nodes()} edges={G.number_of_edges()} "
          f"density={nx.density(G):.3f} "
          f"avg_clustering={nx.average_clustering(G):.3f}")
    for (x, y), v in sorted(k.items(), key=lambda t: t[1]):
        print(f"  kappa({x},{y}) = {v:+.4f}")
    print(f"  MEAN kappa = {vals.mean():+.4f}   min = {vals.min():+.4f}   "
          f"max = {vals.max():+.4f}")
    return vals


# ---------------------------------------------------------------- graph A
# "covenantal": dense, triangle-rich, redundant paths
# two clusters joined by TWO links -> no cut edge
A = nx.Graph()
A.add_edges_from([
    (1, 2), (1, 3), (2, 3), (1, 7), (3, 7),
    (4, 5), (4, 6), (5, 6), (4, 8),
    (3, 4), (7, 8),
])

# ---------------------------------------------------------------- graph B
# "atomised / brokered": two small clusters joined by a single bridge
# identical node and edge counts; joined by ONE link -> a cut edge
B = nx.Graph()
B.add_edges_from([
    (1, 2), (1, 3), (2, 3), (1, 7), (3, 7),
    (4, 5), (4, 6), (5, 6), (4, 8), (5, 8),
    (3, 4),  # the bridge
])

va = report("A: dense / redundant  (proxy: covenantal)", A)
vb = report("B: bridged / brokered (proxy: atomised)", B)

print("\n--- contrast ---")
print(f"mean kappa A = {va.mean():+.4f}")
print(f"mean kappa B = {vb.mean():+.4f}")
print(f"difference   = {va.mean() - vb.mean():+.4f}")
print(f"same node count: {A.number_of_nodes() == B.number_of_nodes()}, "
      f"same edge count: {A.number_of_edges() == B.number_of_edges()}")

# ------------------------------------------------- Fisher-Rao (Bernoulli)
# g(p) = 1/(p(1-p));  d(p1,p2) = 2|arcsin(sqrt p1) - arcsin(sqrt p2)|
def fr_bernoulli(p1, p2):
    return 2.0 * abs(np.arcsin(np.sqrt(p1)) - np.arcsin(np.sqrt(p2)))


print("\n=== Fisher-Rao, Bernoulli family (closed form) ===")
pairs = [(0.50, 0.40), (0.10, 0.02), (0.98, 0.90), (0.50, 0.42)]
for p1, p2 in pairs:
    print(f"  p={p1:.2f} -> q={p2:.2f}:  |dp|={abs(p1-p2):.3f}   "
          f"d_FR={fr_bernoulli(p1, p2):.4f}")
print("  note: equal Euclidean gaps of 0.08 near p=0.5 vs 0.08 near p=0.02")
print(f"  d_FR(0.50,0.42) = {fr_bernoulli(0.50,0.42):.4f}")
print(f"  d_FR(0.10,0.02) = {fr_bernoulli(0.10,0.02):.4f}")
print(f"  ratio = {fr_bernoulli(0.10,0.02)/fr_bernoulli(0.50,0.42):.3f}")
