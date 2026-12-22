"""
mlx.py -- minimal multilayer (multiplex) extension of the graph-bottlenecks cascade.

Conventions (kept identical to the single-layer notes):
  * every edge carries a LENGTH  l_e   (distances use lengths)
  * capacity                    c_e = 1/l_e   (measures / Laplacian weights use capacities)
  * measure at x:               mu_x(z) = c_xz / sum_z' c_xz'   (no idleness, alpha = 0)
  * curvature:                  kappa(x,y) = 1 - W1(mu_x, mu_y) / d(x,y)
  * W1 solved exactly as a small LP (scipy HiGHS), never approximated.

A multiplex is stored as one supra-graph on nodes (layer, i) with
  * intra-layer edges of length 1
  * inter-layer "interchange" edges of length tau  (only at correspondence nodes)
"""
import numpy as np
import networkx as nx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra, connected_components

# --------------------------------------------------------------------------- #
#  generators
# --------------------------------------------------------------------------- #

def two_community_layer(n_half=50, p_in=0.12, seed=0):
    """Two Erdos-Renyi communities joined by nothing (bridge added by caller).
    Each community is redrawn until connected."""
    def community(s):
        for t in range(200):
            g = nx.gnp_random_graph(n_half, p_in, seed=s + 37 * t)
            if nx.is_connected(g):
                return g
        raise RuntimeError("no connected community")
    g1, g2 = community(seed), community(seed + 1000)
    G = nx.Graph()
    G.add_nodes_from(range(2 * n_half))
    G.add_edges_from(g1.edges())
    G.add_edges_from((u + n_half, v + n_half) for u, v in g2.edges())
    return G


def multiplex(n_half=50, p_in=0.12, tau=1.0, n_inter=20, seed=0,
              bridge_a=(0, 50), bridge_b=(1, 51)):
    """
    Two layers ('A' = rail, 'B' = bus) over the same node set, each with two
    communities and ONE planted bridge, at DIFFERENT node pairs.
    Interchange (inter-layer) edges exist only at n_inter correspondence nodes,
    half in each community.
    Returns (supra graph, meta dict).
    """
    rng = np.random.default_rng(seed)
    A = two_community_layer(n_half, p_in, seed=seed)
    B = two_community_layer(n_half, p_in, seed=seed + 7)
    G = nx.Graph()
    for lay, H in (("A", A), ("B", B)):
        for u, v in H.edges():
            G.add_edge((lay, u), (lay, v), length=1.0, kind="intra", layer=lay)
    ba = (("A", bridge_a[0]), ("A", bridge_a[1]))
    bb = (("B", bridge_b[0]), ("B", bridge_b[1]))
    G.add_edge(*ba, length=1.0, kind="intra", layer="A")
    G.add_edge(*bb, length=1.0, kind="intra", layer="B")

    lo = rng.choice(np.arange(0, n_half), size=n_inter // 2, replace=False)
    hi = rng.choice(np.arange(n_half, 2 * n_half), size=n_inter // 2, replace=False)
    inter_nodes = sorted(int(x) for x in np.concatenate([lo, hi]))
    for i in inter_nodes:
        G.add_edge(("A", i), ("B", i), length=float(tau), kind="inter", layer="X")

    meta = dict(n_half=n_half, tau=tau, inter_nodes=inter_nodes,
                bridge_A=ba, bridge_B=bb, seed=seed)
    return G, meta


# --------------------------------------------------------------------------- #
#  geometry
# --------------------------------------------------------------------------- #

def _matrices(G):
    nodes = list(G.nodes())
    idx = {u: i for i, u in enumerate(nodes)}
    n = len(nodes)
    rows, cols, lens, caps = [], [], [], []
    for u, v, d in G.edges(data=True):
        i, j = idx[u], idx[v]
        rows += [i, j]; cols += [j, i]
        lens += [d["length"]] * 2
        caps += [1.0 / d["length"]] * 2
    L = csr_matrix((lens, (rows, cols)), shape=(n, n))
    C = csr_matrix((caps, (rows, cols)), shape=(n, n))
    return nodes, idx, L, C


def all_distances(G):
    nodes, idx, L, C = _matrices(G)
    D = dijkstra(L, directed=False)
    return nodes, idx, D, C


def _w1(mx, my, cost):
    m, k = len(mx), len(my)
    c = cost.reshape(-1)
    Aeq = np.zeros((m + k, m * k))
    for i in range(m):
        Aeq[i, i * k:(i + 1) * k] = 1.0
    for j in range(k):
        Aeq[m + j, j::k] = 1.0
    beq = np.concatenate([mx, my])
    r = linprog(c, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    return float(r.fun)


def kappa_edges(G, edges, cache=None):
    """Exact Ollivier-Ricci curvature for the listed edges of G."""
    if cache is None:
        nodes, idx, D, C = all_distances(G)
    else:
        nodes, idx, D, C = cache
    out = {}
    for (x, y) in edges:
        if not G.has_edge(x, y):
            out[(x, y)] = np.nan
            continue
        nx_, ny_ = list(G.neighbors(x)), list(G.neighbors(y))
        ix = [idx[z] for z in nx_]; iy = [idx[z] for z in ny_]
        cx = np.array([1.0 / G[x][z]["length"] for z in nx_]); cx /= cx.sum()
        cy = np.array([1.0 / G[y][z]["length"] for z in ny_]); cy /= cy.sum()
        cost = D[np.ix_(ix, iy)]
        d = D[idx[x], idx[y]]
        out[(x, y)] = 1.0 - _w1(cx, cy, cost) / d
    return out


def kappa_all(G):
    cache = all_distances(G)
    return kappa_edges(G, list(G.edges()), cache=cache)


# --------------------------------------------------------------------------- #
#  spectra
# --------------------------------------------------------------------------- #

def laplacian(G, nodes=None):
    if nodes is None:
        nodes = list(G.nodes())
    idx = {u: i for i, u in enumerate(nodes)}
    n = len(nodes)
    W = np.zeros((n, n))
    for u, v, d in G.edges(data=True):
        c = 1.0 / d["length"]
        W[idx[u], idx[v]] = c
        W[idx[v], idx[u]] = c
    return np.diag(W.sum(1)) - W, nodes, idx


def fiedler(G):
    L, nodes, idx = laplacian(G)
    w, V = np.linalg.eigh(L)
    order = np.argsort(w)
    return w[order], V[:, order], nodes, idx


def fiedler_screen(G, budget):
    """Keep the `budget` fraction of edges with the largest |f_u - f_v|."""
    w, V, nodes, idx = fiedler(G)
    f = V[:, 1]
    scored = sorted(((abs(f[idx[u]] - f[idx[v]]), (u, v)) for u, v in G.edges()),
                    reverse=True)
    k = max(1, int(round(budget * len(scored))))
    return [e for _, e in scored[:k]], f, nodes, idx, w


def coupled_bases(G, meta, k=10):
    """
    Coupled quasi-harmonic bases, closed-form instance:
    truncated eigenbases of the two layer Laplacians, aligned by orthogonal
    Procrustes on the correspondence (interchange) nodes.  No coupling weight.
    Returns per-layer aligned basis vectors (dict layer -> (nodes, Phi)).
    """
    out = {}
    for lay in ("A", "B"):
        sub = G.subgraph([u for u in G.nodes() if u[0] == lay]).copy()
        L, nodes, idx = laplacian(sub)
        w, V = np.linalg.eigh(L)
        o = np.argsort(w)
        out[lay] = dict(nodes=nodes, idx=idx, Phi=V[:, o[:k]], eig=w[o[:k]])
    corr = meta["inter_nodes"]
    FA = np.array([out["A"]["Phi"][out["A"]["idx"][("A", i)]] for i in corr])
    FB = np.array([out["B"]["Phi"][out["B"]["idx"][("B", i)]] for i in corr])
    # orthogonal R minimising || FA - FB R ||_F
    U, s, Vt = np.linalg.svd(FB.T @ FA)
    R = U @ Vt
    out["B"]["Phi_aligned"] = out["B"]["Phi"] @ R
    out["A"]["Phi_aligned"] = out["A"]["Phi"]
    out["residual"] = float(np.linalg.norm(FA - FB @ R) / max(np.linalg.norm(FA), 1e-12))
    out["R"] = R
    return out


# --------------------------------------------------------------------------- #
#  dynamics
# --------------------------------------------------------------------------- #

def consensus_margin(G):
    """Discrete consensus x(k+1) = (I - gamma L) x(k); gamma = 1/lambda_max.
    Returns lambda_2, lambda_max, and the Lyapunov contraction factor rho."""
    L, nodes, idx = laplacian(G)
    w = np.linalg.eigvalsh(L)
    lam2, lmax = float(w[1]), float(w[-1])
    gamma = 1.0 / lmax
    rho = max(abs(1 - gamma * lam2), abs(1 - gamma * lmax))
    return lam2, lmax, rho


def kuramoto_resync(G, K=2.0, kick=1.0, T=40.0, dt=0.01, seed=0):
    """Time for the order parameter to return above 0.99 after a phase kick
    applied to one community of layer A.  RK4, coupling K, identical frequencies."""
    L, nodes, idx = laplacian(G)
    n = len(nodes)
    Wm = np.diag(np.diag(L)) - L  # capacity matrix
    rng = np.random.default_rng(seed)
    theta = 0.01 * rng.standard_normal(n)
    kicked = np.array([1.0 if (u[0] == "A" and u[1] < 50) else 0.0 for u in nodes])
    theta = theta + kick * kicked

    def f(th):
        d = th[None, :] - th[:, None]
        return K * (Wm * np.sin(d)).sum(1)

    steps = int(T / dt)
    for s in range(steps):
        k1 = f(theta); k2 = f(theta + 0.5 * dt * k1)
        k3 = f(theta + 0.5 * dt * k2); k4 = f(theta + dt * k3)
        theta = theta + dt / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)
        r = abs(np.exp(1j * theta).mean())
        if r > 0.99:
            return s * dt, r
    return np.nan, abs(np.exp(1j * theta).mean())


# --------------------------------------------------------------------------- #
#  candidate universes and selectors
# --------------------------------------------------------------------------- #

def candidates(G, meta, watched, pool=400, seed=0, classes=("A", "B", "X")):
    """
    Candidate actions, three classes:
      'A' : new intra-layer edge in layer A
      'B' : new intra-layer edge in layer B
      'X' : new interchange (inter-layer) edge at a node that has none
    Intra candidates are drawn from the 2-hop balls of the watched endpoints
    (same restriction as the single-layer notes), then sub-sampled to `pool`.
    """
    rng = np.random.default_rng(seed)
    ends = set()
    for (u, v) in watched:
        ends |= {u, v}
    # correspondence-guided seeds: an endpoint (lay, i) seeds ball growth in
    # BOTH layers, at (A, i) and (B, i) -- the multiplex analogue of the
    # neighbourhood-of-bottleneck universe used in the single-layer notes.
    balls = {}
    for lay in ("A", "B"):
        seeds = {(lay, e[1]) for e in ends if G.has_node((lay, e[1]))}
        ball = set()
        for s in seeds:
            sub = G.subgraph([u for u in G.nodes() if u[0] == lay])
            ball |= set(nx.single_source_shortest_path_length(sub, s, cutoff=2).keys())
        balls[lay] = {u for u in ball if u[0] == lay}
        if not balls[lay]:
            balls[lay] = {u for u in G.nodes() if u[0] == lay}

    cands = []
    for lay in ("A", "B"):
        if lay not in classes:
            continue
        nodes = sorted(balls[lay])
        for i, u in enumerate(nodes):
            for v in nodes[i + 1:]:
                if not G.has_edge(u, v):
                    cands.append((u, v, lay))
    if "X" in classes:
        have = {u[1] for u in G.nodes() if any(w[0] != u[0] for w in G.neighbors(u))}
        near = {u[1] for lay in ("A", "B") for u in balls[lay]}
        for i in sorted(near):
            if i not in have and G.has_node(("A", i)) and G.has_node(("B", i)):
                cands.append((("A", i), ("B", i), "X"))
    rng.shuffle(cands)
    keep, byclass = [], {c: 0 for c in ("A", "B", "X")}
    quota = {c: pool // max(1, len(classes)) for c in classes}
    for (u, v, c) in cands:
        if byclass[c] < quota.get(c, 0):
            keep.append((u, v, c)); byclass[c] += 1
    return keep


def add_edge(G, u, v, cls, tau):
    H = G.copy()
    H.add_edge(u, v, length=(tau if cls == "X" else 1.0),
               kind=("inter" if cls == "X" else "intra"),
               layer=("X" if cls == "X" else cls))
    return H


def objective(G, watched):
    k = kappa_edges(G, watched)
    return min(k.values()), k


def greedy_fortify(G, meta, watched, K=4, classes=("A", "B", "X"),
                   pool=300, seed=0):
    """Curvature-greedy on the watched set, restricted to the given classes."""
    H = G.copy()
    picks, traj = [], []
    for step in range(K):
        cands = candidates(H, meta, watched, pool=pool, seed=seed + step,
                           classes=classes)
        best, best_val = None, -np.inf
        for (u, v, c) in cands:
            val, _ = objective(add_edge(H, u, v, c, meta["tau"]), watched)
            if val > best_val:
                best, best_val = (u, v, c), val
        H = add_edge(H, *best, meta["tau"])
        picks.append(best); traj.append(best_val)
    return H, picks, traj


def ghosh_boyd_fortify(G, meta, watched, K=4, classes=("A", "B", "X"),
                       pool=300, seed=0):
    """Classical algebraic-connectivity greedy: maximise (f_u - f_v)^2."""
    H = G.copy()
    picks = []
    for step in range(K):
        w, V, nodes, idx = fiedler(H)
        f = V[:, 1]
        cands = candidates(H, meta, watched, pool=pool, seed=seed + step,
                           classes=classes)
        best = max(cands, key=lambda t: (f[idx[t[0]]] - f[idx[t[1]]]) ** 2)
        H = add_edge(H, *best, meta["tau"])
        picks.append(best)
    return H, picks


def random_fortify(G, meta, watched, K=4, classes=("A", "B", "X"),
                   pool=300, seed=0):
    rng = np.random.default_rng(seed)
    H = G.copy()
    picks = []
    for step in range(K):
        cands = candidates(H, meta, watched, pool=pool, seed=seed + 500 + step,
                           classes=classes)
        u, v, c = cands[rng.integers(len(cands))]
        H = add_edge(H, u, v, c, meta["tau"])
        picks.append((u, v, c))
    return H, picks


def braess_count(k_before, k_after, layer_filter=None, eps=1e-9):
    """Edges whose curvature decreased.  layer_filter: 'A'/'B'/'X' or None."""
    n, worst = 0, 0.0
    for e, kb in k_before.items():
        if e not in k_after:
            continue
        if layer_filter is not None:
            lay = "X" if e[0][0] != e[1][0] else e[0][0]
            if lay != layer_filter:
                continue
        d = k_after[e] - kb
        if d < -eps:
            n += 1
            worst = min(worst, d)
    return n, worst


def k_unpeel(G, K=4, watched=None):
    """Remove argmin-kappa, recompute, repeat."""
    H = G.copy()
    seq = []
    for step in range(K):
        k = kappa_all(H)
        e = min(k, key=k.get)
        lay = "X" if e[0][0] != e[1][0] else e[0][0]
        rec = dict(step=step + 1, edge=(str(e[0]), str(e[1])), layer=lay,
                   kappa=float(k[e]))
        if watched:
            rec["watched"] = {f"{a}-{b}": (float(k[(a, b)]) if (a, b) in k else None)
                              for (a, b) in watched}
        H.remove_edge(*e)
        ncomp, lab = connected_components(
            csr_matrix(nx.to_numpy_array(H)), directed=False)
        rec["ncomp"] = int(ncomp)
        rec["lcc"] = float(np.bincount(lab).max() / H.number_of_nodes())
        seq.append(rec)
    return seq, H


# --------------------------------------------------------------------------- #
#  dynamics, part II: direction-aware (ISS-style) certificates
# --------------------------------------------------------------------------- #

def spectrum(G, nodes=None):
    L, nodes, idx = laplacian(G, nodes)
    w, V = np.linalg.eigh(L)
    return w, V, nodes, idx


def decay_time(G, w0, eps=0.01, nodes=None):
    """Exact continuous-time consensus x(t) = exp(-Lt) x0.
    Returns the time at which the deviation from the mean falls below eps of
    its initial value.  No step size, no LMI: a closed-form read of the same
    Lyapunov function V(x) = 1/2 ||x - mean||^2."""
    lam, V, nodes, idx = spectrum(G, nodes)
    c = V.T @ (w0 - w0.mean())
    c2 = c[1:] ** 2
    lam1 = lam[1:]
    tot = c2.sum()
    if tot <= 0:
        return 0.0
    lo, hi = 0.0, 1.0
    while np.sqrt((c2 * np.exp(-2 * lam1 * hi)).sum() / tot) > eps and hi < 1e5:
        hi *= 2
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if np.sqrt((c2 * np.exp(-2 * lam1 * mid)).sum() / tot) > eps:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def iss_gain(G, w0, nodes=None):
    """Steady-state deviation under a persistent injection w0 (mean-removed):
    g(w) = ||L^+ w|| / ||w||.  This is the ISS gain of linear consensus for
    THAT direction; the worst case over all directions is 1/lambda_2."""
    lam, V, nodes, idx = spectrum(G, nodes)
    w = w0 - w0.mean()
    c = V.T @ w
    denom = np.linalg.norm(w)
    if denom == 0:
        return 0.0
    resp = c[1:] / lam[1:]
    return float(np.linalg.norm(resp) / denom)


def grounded_margin(G, absorbing, nodes=None):
    """Smallest eigenvalue of the grounded (Dirichlet) Laplacian: the decay
    rate of a dissipative process whose equilibrium is zero, not the mean.
    absorbing: list of nodes held at 0 (solvent banks, slack buses, sinks)."""
    L, nodes, idx = laplacian(G, nodes)
    keep = [i for i, u in enumerate(nodes) if u not in set(absorbing)]
    Lg = L[np.ix_(keep, keep)]
    return float(np.linalg.eigvalsh(Lg)[0])


def crossing_time(G, w0, target_mask, frac=0.1, nodes=None):
    """Time for the mean state over `target_mask` to reach `frac` of the
    initial mean of the perturbed set: how fast the disturbance SPREADS.
    Same operator as decay_time -- the point is that both move together."""
    lam, V, nodes, idx = spectrum(G, nodes)
    c = V.T @ w0
    m = target_mask.astype(float)
    m = m / max(m.sum(), 1)
    proj = (m @ V)
    start = float(w0[w0 > 0].mean()) if (w0 > 0).any() else 1.0
    lo, hi = 0.0, 200.0
    def val(t):
        return float((proj * c * np.exp(-lam * t)).sum())
    if val(hi) < frac * start:
        return None
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if val(mid) < frac * start:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def shock_vector(G, pred, nodes=None):
    L, nodes, idx = laplacian(G, nodes)
    return np.array([1.0 if pred(u) else 0.0 for u in nodes]), nodes


def iss_greedy_fortify(G, meta, shock_pred, K=4, classes=("A", "B", "X"),
                       pool=300, seed=0, mode="gain"):
    """Greedy on a DIRECTION-AWARE certificate: minimise g(w) (mode='gain')
    or the decay time (mode='time') for the stated shock direction."""
    H = G.copy()
    picks, traj = [], []
    for step in range(K):
        cands = candidates(H, meta, [meta["bridge_A"]], pool=pool,
                           seed=seed + step, classes=classes)
        best, best_val = None, np.inf
        for (u, v, c) in cands:
            J = add_edge(H, u, v, c, meta["tau"])
            w0, nodes = shock_vector(J, shock_pred)
            val = (iss_gain(J, w0, nodes) if mode == "gain"
                   else decay_time(J, w0, nodes=nodes))
            if val < best_val:
                best, best_val = (u, v, c), val
        H = add_edge(H, *best, meta["tau"])
        picks.append(best); traj.append(float(best_val))
    return H, picks, traj


def local_ball_gain(G, edge, w0_pred, h=2, tau=1.0):
    """The 'localised Lyapunov ball' shortcut: build the h-hop subgraph around
    an edge, ground its boundary, and score the candidate there only."""
    u, v = edge
    ball = set()
    for s in (u, v):
        if G.has_node(s):
            ball |= set(nx.single_source_shortest_path_length(G, s, cutoff=h))
    sub = G.subgraph(ball).copy()
    if sub.number_of_nodes() < 3:
        return None
    boundary = [x for x in sub.nodes()
                if any(y not in ball for y in G.neighbors(x))]
    if len(boundary) >= sub.number_of_nodes() - 1:
        boundary = boundary[:max(1, sub.number_of_nodes() // 4)]
    try:
        return grounded_margin(sub, boundary)
    except Exception:
        return None
