"""
lyap1.py -- one graph, three terms.

Curvature (transport geometry) + the Laplacian/Dirichlet brake (signal) +
the Lyapunov margin (dynamics), on a SINGLE graph, with the cascade in front.

Conventions inherited from the earlier notes:
  * every edge carries a length l_e; capacity c_e = 1/l_e
  * mu_x(z) = c_xz / sum c;  kappa(x,y) = 1 - W1(mu_x, mu_y)/d(x,y), exact LP
  * Laplacian weights are capacities
  * dynamics: xdot = -L x  (consensus);  V(x) = 1/2 ||x - mean||^2
    so  Vdot(x) = -x^T L x  -- the Dirichlet energy IS the dissipation rate.
"""
import numpy as np
import networkx as nx
import mlx   # kappa_edges, kappa_all, laplacian, all_distances


# --------------------------------------------------------------------------- #
#  families (single layer, planted)
# --------------------------------------------------------------------------- #

def two_community(n_half=100, p_in=0.12, seed=0, n_bridges=1):
    """Two ER communities joined by n_bridges planted edges."""
    def comm(s):
        for t in range(300):
            g = nx.gnp_random_graph(n_half, p_in, seed=s + 37 * t)
            if nx.is_connected(g):
                return g
        raise RuntimeError
    g1, g2 = comm(seed), comm(seed + 1000)
    G = nx.Graph()
    G.add_nodes_from(range(2 * n_half))
    for u, v in g1.edges():
        G.add_edge(u, v, length=1.0)
    for u, v in g2.edges():
        G.add_edge(u + n_half, v + n_half, length=1.0)
    bridges = [(i, n_half + i) for i in range(n_bridges)]
    for u, v in bridges:
        G.add_edge(u, v, length=1.0)
    comm_id = np.array([0] * n_half + [1] * n_half)
    return G, dict(bridges=bridges, community=comm_id, n_half=n_half, seed=seed)


def interbank(n_core=20, n_periph=180, seed=0, n_cross=3):
    """Two national core-periphery systems joined by n_cross exposures."""
    rng = np.random.default_rng(seed)
    G = nx.Graph()
    N = n_core + n_periph
    for country in (0, 1):
        off = country * N
        core = [off + i for i in range(n_core)]
        for i in range(n_core):
            for j in range(i + 1, n_core):
                if rng.random() < 0.45:
                    G.add_edge(core[i], core[j], length=1.0)
        for k in range(n_periph):
            p = off + n_core + k
            for c in rng.choice(core, size=int(rng.integers(1, 3)), replace=False):
                G.add_edge(p, int(c), length=1.0)
        sub = G.subgraph([off + i for i in range(N)])
        if not nx.is_connected(sub):
            for comp in list(nx.connected_components(sub))[1:]:
                G.add_edge(next(iter(comp)), core[0], length=1.0)
    cross = [(i, N + i) for i in range(n_cross)]
    for u, v in cross:
        G.add_edge(u, v, length=1.0)
    comm_id = np.array([0] * N + [1] * N)
    return G, dict(bridges=cross, community=comm_id, n_half=N, seed=seed)


# --------------------------------------------------------------------------- #
#  signal
# --------------------------------------------------------------------------- #

def make_signal(G, meta, d=16, alpha=1.0, noise=1.0, seed=0):
    """Node features in R^d drawn around a group centroid.
    alpha = 1: signal groups coincide with the topological communities
             (geometry and signal are in maximal conflict);
    alpha = 0: signal groups are independent of topology;
    in between: a fraction alpha of nodes keep their community label."""
    rng = np.random.default_rng(seed + 99)
    nodes = list(G.nodes())
    comm = meta["community"]
    lab = comm.copy()
    flip = rng.random(len(lab)) > alpha
    lab[flip] = rng.integers(0, 2, size=int(flip.sum()))
    centroids = rng.standard_normal((2, d)) * 2.0
    X = centroids[lab] + noise * rng.standard_normal((len(nodes), d))
    return X, lab


def dirichlet_energy(G, X, nodes=None):
    if nodes is None:
        nodes = list(G.nodes())
    idx = {u: i for i, u in enumerate(nodes)}
    e = 0.0
    for u, v, dd in G.edges(data=True):
        e += (1.0 / dd["length"]) * np.sum((X[idx[u]] - X[idx[v]]) ** 2)
    return float(0.5 * e)


# --------------------------------------------------------------------------- #
#  the four potentials -- every selector in this family is (phi_u - phi_v)^2
# --------------------------------------------------------------------------- #

def potentials(G, X, shock, nodes=None):
    """Returns a dict of node potentials whose squared edge-difference is the
    first-order score of one of the classical selectors."""
    L, nodes, idx = mlx.laplacian(G, nodes)
    lam, V = np.linalg.eigh(L)
    f2 = V[:, 1]
    w = shock - shock.mean()
    # steady-state response y = L^+ w
    inv = np.zeros_like(lam)
    inv[1:] = 1.0 / lam[1:]
    y = V @ (inv * (V.T @ w))
    return dict(fiedler=f2, shock=w, response=y), X, nodes, idx, lam


def edge_scores(G, cand, X, shock, nodes=None, eps=1e-12):
    """First-order scores of the four instruments for each candidate edge."""
    pots, X, nodes, idx, lam = potentials(G, X, shock, nodes)
    out = []
    for (u, v) in cand:
        du, dv = idx[u], idx[v]
        brake = float(np.sum((X[du] - X[dv]) ** 2))          # d Tr(X^T L X)
        out.append(dict(
            edge=(u, v),
            ghosh_boyd=float((pots["fiedler"][du] - pots["fiedler"][dv]) ** 2),
            dissipation=float((pots["shock"][du] - pots["shock"][dv]) ** 2),
            iss=float((pots["response"][du] - pots["response"][dv]) ** 2),
            brake=brake,
            ratio=float((pots["shock"][du] - pots["shock"][dv]) ** 2 / (brake + eps)),
        ))
    return out


# --------------------------------------------------------------------------- #
#  exact instruments
# --------------------------------------------------------------------------- #

def kappa_watched(G, watched):
    k = mlx.kappa_edges(G, watched)
    return float(min(k.values()))


def consensus_numbers(G, X, shock, nodes=None):
    L, nodes, idx = mlx.laplacian(G, nodes)
    lam, V = np.linalg.eigh(L)
    w = shock - shock.mean()
    c = V.T @ w
    inv = np.zeros_like(lam); inv[1:] = 1.0 / lam[1:]
    gain = float(np.linalg.norm(inv * c) / max(np.linalg.norm(w), 1e-12))
    return dict(lambda2=float(lam[1]), lambda_max=float(lam[-1]),
                iss_gain=gain,
                dissipation=float(w @ (L @ w)),
                energy=float(np.trace(X.T @ (L @ X))))


def add_edge(G, u, v, length=1.0):
    H = G.copy(); H.add_edge(u, v, length=length)
    return H


def candidate_pool(G, meta, watched, pool=200, seed=0, hops=2):
    """Non-edges in the 2-hop balls of the watched endpoints (the universe used
    in the earlier notes), sub-sampled to `pool`."""
    rng = np.random.default_rng(seed)
    ends = set()
    for (u, v) in watched:
        ends |= {u, v}
    ball = set()
    for e in ends:
        ball |= set(nx.single_source_shortest_path_length(G, e, cutoff=hops))
    ball = sorted(ball)
    cands = [(u, v) for i, u in enumerate(ball) for v in ball[i + 1:]
             if not G.has_edge(u, v)]
    rng.shuffle(cands)
    return cands[:pool]


# --------------------------------------------------------------------------- #
#  selectors
# --------------------------------------------------------------------------- #

def three_term_greedy(G, meta, watched, X, shock, K=3, gamma=0.0, beta=0.0,
                      pool=200, seed=0, record=False):
    """score = d(min kappa)  -  gamma * brake~  +  beta * dissipation~

    The two penalty terms are rescaled at every step by
    max(d kappa) / median(term) over the candidate pool, so gamma = beta = 1
    means "a median-brake edge costs exactly as much as the best curvature gain
    available at this step buys".  gamma = beta = 0 recovers the curvature
    greedy of Note #3."""
    H = G.copy()
    picks, traj, log = [], [], []
    for step in range(K):
        cands = candidate_pool(H, meta, watched, pool=pool, seed=seed + step)
        sc = {t["edge"]: t for t in edge_scores(H, cands, X, shock)}
        base = kappa_watched(H, watched)
        dks = {}
        for (u, v) in cands:
            dks[(u, v)] = kappa_watched(add_edge(H, u, v), watched) - base
        mk = max(max(dks.values()), 1e-12)   # the best gain available now
        mb = np.median([sc[e]["brake"] for e in cands]) + 1e-12
        md = np.median([sc[e]["dissipation"] for e in cands]) + 1e-12
        best, best_val = None, -np.inf
        for e in cands:
            val = (dks[e] - gamma * (mk / mb) * sc[e]["brake"]
                   + beta * (mk / md) * sc[e]["dissipation"])
            if val > best_val:
                best, best_val = e, val
        H = add_edge(H, *best)
        picks.append(best); traj.append(float(dks[best]))
        if record:
            log.append(dict(step=step + 1, dk=float(dks[best]),
                            brake=float(sc[best]["brake"]),
                            diss=float(sc[best]["dissipation"]),
                            best_dk_available=float(max(dks.values()))))
    return (H, picks, traj, log) if record else (H, picks, traj)


def cheap_ratio_greedy(G, meta, watched, X, shock, K=3, pool=200, seed=0):
    """The selector the algebra suggests: dissipation bought per unit of signal
    damage.  No LP, no eigensolve inside the loop."""
    H = G.copy()
    picks = []
    for step in range(K):
        cands = candidate_pool(H, meta, watched, pool=pool, seed=seed + step)
        sc = edge_scores(H, cands, X, shock)
        best = max(sc, key=lambda t: t["ratio"])
        H = add_edge(H, *best["edge"])
        picks.append(best["edge"])
    return H, picks


def single_score_greedy(G, meta, watched, X, shock, key, K=3, pool=200, seed=0):
    H = G.copy(); picks = []
    for step in range(K):
        cands = candidate_pool(H, meta, watched, pool=pool, seed=seed + step)
        sc = edge_scores(H, cands, X, shock)
        best = max(sc, key=lambda t: t[key])
        H = add_edge(H, *best["edge"])
        picks.append(best["edge"])
    return H, picks


# --------------------------------------------------------------------------- #
#  downstream proxy: label propagation accuracy
# --------------------------------------------------------------------------- #

def propagation_accuracy(G, X, labels, steps=2, frac=0.1, trials=5, seed=0):
    """Smooth features over the graph, then nearest-centroid from a small
    labelled seed set.  A cheap stand-in for the GNN of Note #3."""
    nodes = list(G.nodes())
    idx = {u: i for i, u in enumerate(nodes)}
    n = len(nodes)
    A = np.zeros((n, n))
    for u, v, d in G.edges(data=True):
        c = 1.0 / d["length"]
        A[idx[u], idx[v]] = c; A[idx[v], idx[u]] = c
    deg = A.sum(1); deg[deg == 0] = 1.0
    P = A / deg[:, None]
    Z = X.copy()
    for _ in range(steps):
        Z = 0.5 * Z + 0.5 * (P @ Z)
    rng = np.random.default_rng(seed)
    classes = np.unique(labels)
    accs = []
    for t in range(trials):
        mask = rng.random(n) < frac
        if any((mask & (labels == c)).sum() == 0 for c in classes):
            continue
        cents = np.array([Z[mask & (labels == c)].mean(0) for c in classes])
        pred = classes[np.argmin(((Z[:, None, :] - cents[None]) ** 2).sum(-1),
                                 axis=1)]
        accs.append(float((pred[~mask] == labels[~mask]).mean()))
    if not accs:
        return float("nan"), float("nan")
    return float(np.mean(accs)), float(np.std(accs))


# --------------------------------------------------------------------------- #
#  closed loop
# --------------------------------------------------------------------------- #

def self_heal(G, meta, watched, X, labels, shock, rounds=10, shock_size=4,
              budget=4, policy="curvature", seed=0, pool=120):
    rng = np.random.default_rng(seed)
    H = G.copy()
    hist = []
    for r in range(rounds):
        edges = list(H.edges())
        drop = [edges[i] for i in rng.choice(len(edges), shock_size,
                                             replace=False)]
        H.remove_edges_from(drop)
        if policy != "none":
            for b in range(budget):
                cands = candidate_pool(H, meta, watched, pool=pool,
                                       seed=int(rng.integers(1 << 30)))
                if not cands:
                    break
                if policy == "random":
                    pick = cands[int(rng.integers(len(cands)))]
                elif policy == "ratio":
                    sc = edge_scores(H, cands, X, shock)
                    pick = max(sc, key=lambda t: t["ratio"])["edge"]
                elif policy == "spectral":
                    sc = edge_scores(H, cands, X, shock)
                    pick = max(sc, key=lambda t: t["ghosh_boyd"])["edge"]
                elif policy == "curvature":
                    base = kappa_watched(H, [e for e in watched
                                             if H.has_edge(*e)] or watched[:1])
                    wl = [e for e in watched if H.has_edge(*e)] or watched[:1]
                    pick = max(cands, key=lambda t:
                               kappa_watched(add_edge(H, *t), wl))
                H = add_edge(H, *pick)
        wl = [e for e in watched if H.has_edge(*e)]
        acc, _ = propagation_accuracy(H, X, labels, seed=seed)
        nums = consensus_numbers(H, X, shock)
        hist.append(dict(round=r + 1,
                         kappa=(kappa_watched(H, wl) if wl else None),
                         lambda2=nums["lambda2"], energy=nums["energy"],
                         iss_gain=nums["iss_gain"], acc=acc,
                         lcc=float(max(len(c) for c in
                                       nx.connected_components(H))
                                   / H.number_of_nodes())))
    return H, hist


def two_country_blocks(n_block=50, p_in=0.15, p_out=0.02, seed=0, n_bridges=1):
    """Four blocks of n_block nodes; blocks 0,1 form country A and 2,3 country B,
    joined inside a country at p_out and between countries by n_bridges planted
    edges.  Labels are BLOCKS (finer than the topological split the bottleneck
    lives on), so the downstream task can be damaged by careless rewiring --
    the single-graph analogue of Cora's structure in Note #3."""
    rng = np.random.default_rng(seed)
    n = 4 * n_block
    block = np.repeat(np.arange(4), n_block)
    country = (block >= 2).astype(int)
    G = nx.Graph(); G.add_nodes_from(range(n))
    for i in range(n):
        for j in range(i + 1, n):
            if block[i] == block[j]:
                p = p_in
            elif country[i] == country[j]:
                p = p_out
            else:
                p = 0.0
            if p and rng.random() < p:
                G.add_edge(i, j, length=1.0)
    for comp in list(nx.connected_components(G))[1:]:
        G.add_edge(next(iter(comp)), 0, length=1.0)
    bridges = [(i, 2 * n_block + i) for i in range(n_bridges)]
    for u, v in bridges:
        G.add_edge(u, v, length=1.0)
    return G, dict(bridges=bridges, community=country, block=block,
                   n_half=2 * n_block, seed=seed)


def block_signal(G, meta, d=16, noise=3.0, seed=0, alpha=1.0):
    """Features around a per-BLOCK centroid; alpha mixes block labels towards
    random, decoupling the signal from the topology."""
    rng = np.random.default_rng(seed + 99)
    lab = meta["block"].copy()
    flip = rng.random(len(lab)) > alpha
    lab[flip] = rng.integers(0, 4, size=int(flip.sum()))
    cent = rng.standard_normal((4, d)) * 2.0
    X = cent[lab] + noise * rng.standard_normal((len(lab), d))
    return X, lab


def local_shock(G, meta, seed=0, hops=2):
    """A graded disturbance supported on the ball around a bottleneck endpoint."""
    rng = np.random.default_rng(seed + 7)
    nodes = list(G.nodes())
    u = meta["bridges"][0][0]
    ball = set(nx.single_source_shortest_path_length(G, u, cutoff=hops))
    w = np.array([rng.standard_normal() if x in ball else 0.0 for x in nodes])
    return w - w.mean()


def systemic_shock(G, meta):
    """The community indicator: the slowest, most damaging direction."""
    nodes = list(G.nodes())
    w = np.array([1.0 if meta["community"][x] == 0 else 0.0 for x in nodes])
    return w - w.mean()


def signal_theta(G, meta, theta=0.0, d=16, noise=5.0, seed=0):
    """Features whose group structure is interpolated between the BLOCK
    partition (finer than the bottleneck, theta=0) and the COUNTRY partition
    (exactly the direction the systemic shock lives in, theta=1).
    theta is therefore the angle between "what you want to preserve" and
    "what you want to dissipate"."""
    rng = np.random.default_rng(seed + 99)
    blk = meta["block"]; ctry = meta["community"]
    cb = rng.standard_normal((4, d)) * 2.0
    cc = rng.standard_normal((2, d)) * 2.0
    X = (1 - theta) * cb[blk] + theta * cc[ctry] + noise * rng.standard_normal(
        (len(blk), d))
    lab = blk if theta < 0.5 else ctry
    return X, lab


def smooth_features(G, X, steps=3):
    """Low-pass the features on the graph before they enter the brake:
    the brake on raw features measures noise, the brake on smoothed features
    measures structure."""
    nodes = list(G.nodes()); idx = {u: i for i, u in enumerate(nodes)}
    n = len(nodes)
    A = np.zeros((n, n))
    for u, v, d in G.edges(data=True):
        c = 1.0 / d["length"]
        A[idx[u], idx[v]] = c; A[idx[v], idx[u]] = c
    deg = A.sum(1); deg[deg == 0] = 1.0
    P = A / deg[:, None]
    Z = X.copy()
    for _ in range(steps):
        Z = 0.5 * Z + 0.5 * (P @ Z)
    return Z
