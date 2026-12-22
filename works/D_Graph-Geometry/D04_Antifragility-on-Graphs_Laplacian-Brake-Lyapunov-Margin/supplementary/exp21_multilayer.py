"""
exp21_multilayer.py -- the measurements behind Practitioner's Note #4
(multilayer bottlenecks: supra-Laplacian screening, coupled bases,
cross-layer budgets, cross-layer Braess, interdependence, Lyapunov margin).

Run: python3 exp21_multilayer.py            (~4 min, 1 vCPU)
Writes results.json next to itself.  Every number in the note comes from here.
"""
import json, time, sys
import numpy as np
import networkx as nx
import mlx

SEEDS = [1, 2, 3]
OUT = {}
T0 = time.time()


def log(*a):
    print("[%6.1fs]" % (time.time() - T0), *a, flush=True)


def kget(k, e):
    return float(k[e]) if e in k else float(k[(e[1], e[0])])


def layer_of(e):
    return "X" if e[0][0] != e[1][0] else e[0][0]


# ===========================================================================
# E1  what the second layer donates for free, and where the transfer must sit
# ===========================================================================
def e1():
    rows = []
    for seed in SEEDS:
        # (a) layer A alone
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        A = G.subgraph([u for u in G.nodes() if u[0] == "A"]).copy()
        kA = mlx.kappa_edges(A, [meta["bridge_A"]])
        alone = kget(kA, meta["bridge_A"])

        # (b) supra, interchanges at random nodes
        k_rand = kget(mlx.kappa_edges(G, [meta["bridge_A"]]), meta["bridge_A"])

        # (c) supra, interchanges forced onto both bridge endpoints
        G2, meta2 = mlx.multiplex(seed=seed, tau=1.0)
        for i in (0, 50):
            if not G2.has_edge(("A", i), ("B", i)):
                G2.add_edge(("A", i), ("B", i), length=1.0, kind="inter", layer="X")
                meta2["inter_nodes"] = sorted(set(meta2["inter_nodes"]) | {i})
        k_at = kget(mlx.kappa_edges(G2, [meta["bridge_A"]]), meta["bridge_A"])

        # (d) tau sweep on variant (c)
        sweep = {}
        for tau in (0.5, 1.0, 2.0, 4.0):
            H, m = mlx.multiplex(seed=seed, tau=tau)
            for i in (0, 50):
                if not H.has_edge(("A", i), ("B", i)):
                    H.add_edge(("A", i), ("B", i), length=tau,
                               kind="inter", layer="X")
            sweep[tau] = kget(mlx.kappa_edges(H, [meta["bridge_A"]]),
                              meta["bridge_A"])
        rows.append(dict(seed=seed, layer_alone=alone, supra_random_transfer=k_rand,
                         supra_transfer_at_choke=k_at, tau_sweep=sweep,
                         endpoints_are_interchange=[
                             int(G.has_edge(("A", 0), ("B", 0))),
                             int(G.has_edge(("A", 50), ("B", 50)))]))
        log("E1 seed", seed, "alone %.3f rand %.3f at-choke %.3f" %
            (alone, k_rand, k_at))
    return rows


# ===========================================================================
# E1b  the other book: survivability / detour length when the bridge fails
# ===========================================================================
def e1b():
    rows = []
    for seed in SEEDS:
        rec = dict(seed=seed)
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        a, b = meta["bridge_A"]
        # layer A alone
        A = G.subgraph([u for u in G.nodes() if u[0] == "A"]).copy()
        A.remove_edge(a, b)
        rec["layer_alone_connected"] = bool(nx.has_path(A, a, b))
        rec["layer_alone_lcc"] = float(
            max(len(c) for c in nx.connected_components(A)) / A.number_of_nodes())
        # supra, random transfers
        for label, force in (("random_transfers", False), ("transfer_at_choke", True)):
            for tau in (0.5, 1.0, 2.0, 4.0):
                H, m = mlx.multiplex(seed=seed, tau=tau)
                if force:
                    for i in (a[1], b[1]):
                        if not H.has_edge(("A", i), ("B", i)):
                            H.add_edge(("A", i), ("B", i), length=tau,
                                       kind="inter", layer="X")
                H.remove_edge(a, b)
                if nx.has_path(H, a, b):
                    d = nx.shortest_path_length(H, a, b, weight="length")
                    hops = nx.shortest_path_length(H, a, b)
                else:
                    d, hops = None, None
                rec["%s_tau%.2g" % (label, tau)] = dict(
                    detour_length=(None if d is None else float(d)),
                    detour_hops=hops,
                    lcc=float(max(len(c) for c in nx.connected_components(H))
                              / H.number_of_nodes()))
        rows.append(rec)
        log("E1b seed", seed, "alone connected:", rec["layer_alone_connected"],
            "supra detour(tau=1, random):",
            rec["random_transfers_tau1"]["detour_length"],
            "at-choke:", rec["transfer_at_choke_tau1"]["detour_length"])
    return rows


# ===========================================================================
# E2  the interchange is itself a bottleneck (new species, full scan)
# ===========================================================================
def e2():
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        k = mlx.kappa_all(G)
        srt = sorted(k.items(), key=lambda kv: kv[1])
        top20 = [layer_of(e) for e, _ in srt[:20]]
        rank_a = [i for i, (e, _) in enumerate(srt)
                  if set(e) == set(meta["bridge_A"])][0]
        rank_b = [i for i, (e, _) in enumerate(srt)
                  if set(e) == set(meta["bridge_B"])][0]
        inter = [v for e, v in k.items() if layer_of(e) == "X"]
        intra = [v for e, v in k.items() if layer_of(e) != "X"]
        rows.append(dict(seed=seed, E=G.number_of_edges(),
                         n_inter=len(inter),
                         inter_in_top20=top20.count("X"),
                         rank_bridge_A=rank_a, rank_bridge_B=rank_b,
                         kappa_bridge_A=kget(k, meta["bridge_A"]),
                         kappa_bridge_B=kget(k, meta["bridge_B"]),
                         inter_mean=float(np.mean(inter)),
                         inter_min=float(np.min(inter)),
                         intra_mean=float(np.mean(intra)),
                         intra_min=float(np.min(intra)),
                         global_min=float(srt[0][1]),
                         global_min_layer=layer_of(srt[0][0])))
        log("E2 seed", seed, "ranks A/B", rank_a, rank_b,
            "X in top20:", top20.count("X"))
    return rows


# ===========================================================================
# E3  screening: supra-Fiedler vs per-layer Fiedler vs coupled quasi-harmonic
# ===========================================================================
def e3():
    rows = []
    for seed in SEEDS:
        for tau in (0.5, 1.0, 2.0, 8.0, 16.0, 32.0, 64.0, 128.0):
            G, meta = mlx.multiplex(seed=seed, tau=tau)
            watched = [meta["bridge_A"], meta["bridge_B"]]
            rec = dict(seed=seed, tau=tau, E=G.number_of_edges())
            k = mlx.kappa_all(G)
            srt = sorted(k.items(), key=lambda kv: kv[1])
            top10 = [frozenset(e) for e, _ in srt[:10]]
            top10_layers = [layer_of(e) for e, _ in srt[:10]]
            rec["top10_layers"] = top10_layers
            for budget in (0.01, 0.05, 0.10):
                kept, f, nodes, idx, w = mlx.fiedler_screen(G, budget)
                keptset = {frozenset(e) for e in kept}
                rec["supra_planted@%d%%" % (budget * 100)] = sum(
                    frozenset(e) in keptset for e in watched)
                rec["supra_top10@%d%%" % (budget * 100)] = sum(
                    e in keptset for e in top10)
            w, V, nodes, idx = mlx.fiedler(G)
            f = V[:, 1]
            lay = np.array([1.0 if u[0] == "A" else -1.0 for u in nodes])
            rec["fiedler_layer_corr"] = float(abs(np.corrcoef(f, lay)[0, 1]))
            rec["lambda2"] = float(w[1]); rec["lambda3"] = float(w[2])
            rec["coupling_cut_weight"] = float(len(meta["inter_nodes"]) / tau)

            # --- per-layer Fiedler (no coupling model at all) and coupled bases
            cb = mlx.coupled_bases(G, meta, k=10)
            rec["cb_residual"] = cb["residual"]
            corr = set(meta["inter_nodes"])
            held = [i for i in range(2 * meta["n_half"]) if i not in corr]
            pa = np.array([cb["A"]["Phi_aligned"][cb["A"]["idx"][("A", i)], 1]
                           for i in held])
            pb = np.array([cb["B"]["Phi_aligned"][cb["B"]["idx"][("B", i)], 1]
                           for i in held])
            pb_raw = np.array([cb["B"]["Phi"][cb["B"]["idx"][("B", i)], 1]
                               for i in held])
            rec["cb_heldout_corr"] = float(abs(np.corrcoef(pa, pb)[0, 1]))
            rec["cb_heldout_corr_unaligned"] = float(abs(np.corrcoef(pa, pb_raw)[0, 1]))
            for budget in (0.01, 0.05, 0.10):
                hit_planted, hit_top10 = 0, 0
                for lay_name, bridge in (("A", meta["bridge_A"]),
                                         ("B", meta["bridge_B"])):
                    d = cb[lay_name]
                    phi = d["Phi_aligned"][:, 1]
                    sub = G.subgraph([u for u in G.nodes() if u[0] == lay_name])
                    scored = sorted(((abs(phi[d["idx"][u]] - phi[d["idx"][v]]),
                                      frozenset((u, v)))
                                     for u, v in sub.edges()), reverse=True)
                    kk = max(1, int(round(budget * len(scored))))
                    keep = {e for _, e in scored[:kk]}
                    hit_planted += int(frozenset(bridge) in keep)
                    hit_top10 += sum(e in keep for e in top10)
                rec["coupled_planted@%d%%" % (budget * 100)] = hit_planted
                rec["coupled_top10@%d%%" % (budget * 100)] = hit_top10
            rows.append(rec)
            log("E3 seed", seed, "tau", tau,
                "planted supra/coupled@5%%: %d/%d  top10 supra/coupled@5%%: %d/%d  "
                "corr=%.2f  cb_held=%.2f"
                % (rec["supra_planted@5%"], rec["coupled_planted@5%"],
                   rec["supra_top10@5%"], rec["coupled_top10@5%"],
                   rec["fiedler_layer_corr"], rec["cb_heldout_corr"]))
    return rows


# ===========================================================================
# E4  cross-layer budgets: where does a unit of budget buy the most geometry?
# ===========================================================================
def e4(K=4):
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"]]
        base = kget(mlx.kappa_edges(G, watched), meta["bridge_A"])
        lam2_0, _, rho0 = mlx.consensus_margin(G)
        k_before = mlx.kappa_all(G)
        variants = {}
        for name, classes in (("A only", ("A",)), ("B only", ("B",)),
                              ("X only (transfers)", ("X",)),
                              ("free (A+B+X)", ("A", "B", "X"))):
            t = time.time()
            H, picks, traj = mlx.greedy_fortify(G, meta, watched, K=K,
                                               classes=classes, pool=300,
                                               seed=seed)
            sec = time.time() - t
            lam2, _, rho = mlx.consensus_margin(H)
            k_after = mlx.kappa_all(H)
            nA, wA = mlx.braess_count(k_before, k_after, "A")
            nB, wB = mlx.braess_count(k_before, k_after, "B")
            nX, wX = mlx.braess_count(k_before, k_after, "X")
            variants[name] = dict(
                picks=[[str(p[0]), str(p[1]), p[2]] for p in picks],
                traj=[float(x) for x in traj], final=float(traj[-1]),
                per_edge=float((traj[-1] - base) / K),
                lambda2=lam2, rho=rho, sec=sec,
                braess=dict(A=[nA, wA], B=[nB, wB], X=[nX, wX]),
                global_min_before=float(min(k_before.values())),
                global_min_after=float(min(k_after.values())))
            log("E4 seed", seed, name, "%.3f -> %.3f  (%.1fs)" %
                (base, traj[-1], sec))
        # spectral and random nulls on the free universe
        H, picks = mlx.ghosh_boyd_fortify(G, meta, watched, K=K, pool=300,
                                          seed=seed)
        lam2, _, rho = mlx.consensus_margin(H)
        variants["Ghosh-Boyd (free)"] = dict(
            picks=[[str(p[0]), str(p[1]), p[2]] for p in picks],
            final=kget(mlx.kappa_edges(H, watched), meta["bridge_A"]),
            lambda2=lam2, rho=rho)
        rnd = []
        for r in range(3):
            H, picks = mlx.random_fortify(G, meta, watched, K=K, pool=300,
                                          seed=seed * 100 + r)
            lam2, _, rho = mlx.consensus_margin(H)
            rnd.append(dict(final=kget(mlx.kappa_edges(H, watched),
                                       meta["bridge_A"]),
                            lambda2=lam2, rho=rho,
                            classes=[p[2] for p in picks]))
        variants["random x3 (free)"] = rnd
        rows.append(dict(seed=seed, base=base, lambda2_base=lam2_0, rho_base=rho0,
                         variants=variants))
    return rows


# ===========================================================================
# E4b  under what transfer cost does cross-layer substitution become possible?
#      transfers forced onto both bridge endpoints, tau swept downwards
# ===========================================================================
def e4b(K=2):
    rows = []
    for seed in SEEDS:
        for tau in (0.05, 0.1, 0.25, 0.5, 1.0):
            G, meta = mlx.multiplex(seed=seed, tau=tau)
            a, b = meta["bridge_A"]
            for i in (a[1], b[1]):
                if not G.has_edge(("A", i), ("B", i)):
                    G.add_edge(("A", i), ("B", i), length=tau, kind="inter",
                               layer="X")
                    meta["inter_nodes"] = sorted(set(meta["inter_nodes"]) | {i})
            watched = [meta["bridge_A"]]
            base = kget(mlx.kappa_edges(G, watched), meta["bridge_A"])
            rec = dict(seed=seed, tau=tau, base=base)
            for name, classes in (("A", ("A",)), ("B", ("B",))):
                H, picks, traj = mlx.greedy_fortify(G, meta, watched, K=K,
                                                   classes=classes, pool=200,
                                                   seed=seed)
                rec["%s_final" % name] = float(traj[-1])
                rec["%s_gain" % name] = float(traj[-1] - base)
            rows.append(rec)
            log("E4b seed", seed, "tau", tau,
                "base %.3f  A-gain %+.3f  B-gain %+.3f"
                % (base, rec["A_gain"], rec["B_gain"]))
    return rows


# ===========================================================================
# E5  interdependence: unpeeling the supra-graph and cross-layer stress
# ===========================================================================
def e5(K=6):
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"], meta["bridge_B"]]
        seq, H = mlx.k_unpeel(G, K=K, watched=watched)
        # explicit stress transfer: kill bridge_A, measure layer B
        k0 = mlx.kappa_all(G)
        G2 = G.copy(); G2.remove_edge(*meta["bridge_A"])
        k1 = mlx.kappa_all(G2)
        dB = [k1[e] - k0[e] for e in k0 if e in k1 and layer_of(e) == "B"]
        dX = [k1[e] - k0[e] for e in k0 if e in k1 and layer_of(e) == "X"]
        rows.append(dict(seed=seed, sequence=seq,
                         layers_removed=[r["layer"] for r in seq],
                         bridgeB_before=kget(k0, meta["bridge_B"]),
                         bridgeB_after_A_fails=kget(k1, meta["bridge_B"]),
                         layerB_mean_delta=float(np.mean(dB)),
                         layerB_worst_delta=float(np.min(dB)),
                         layerB_n_worse=int(sum(d < -1e-9 for d in dB)),
                         layerB_n=len(dB),
                         inter_mean_delta=float(np.mean(dX)),
                         inter_worst_delta=float(np.min(dX)))) 
        log("E5 seed", seed, "peel layers", [r["layer"] for r in seq],
            "bridgeB %.3f -> %.3f" % (rows[-1]["bridgeB_before"],
                                      rows[-1]["bridgeB_after_A_fails"]))
    return rows


# ===========================================================================
# E6  the Lyapunov margin: linear consensus and nonlinear Kuramoto
# ===========================================================================
def e6(K=4):
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"]]
        graphs = {"base": G}
        H, _, _ = mlx.greedy_fortify(G, meta, watched, K=K,
                                     classes=("A", "B", "X"), pool=300, seed=seed)
        graphs["curvature-greedy (free)"] = H
        H2, _ = mlx.ghosh_boyd_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        graphs["Ghosh-Boyd (free)"] = H2
        H3, _ = mlx.random_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        graphs["random (free)"] = H3
        rec = dict(seed=seed, variants={})
        for name, H in graphs.items():
            lam2, lmax, rho = mlx.consensus_margin(H)
            t = time.time()
            tsync, r = mlx.kuramoto_resync(H, K=2.0, kick=1.0, seed=seed)
            kw = kget(mlx.kappa_edges(H, watched), meta["bridge_A"])
            rec["variants"][name] = dict(lambda2=lam2, lambda_max=lmax, rho=rho,
                                         kappa_watched=kw,
                                         t_resync=(None if np.isnan(tsync)
                                                   else float(tsync)),
                                         r_end=float(r), sec=time.time() - t)
            log("E6 seed", seed, name, "l2=%.4f rho=%.5f tsync=%s" %
                (lam2, rho, tsync))
        rows.append(rec)
    return rows


# ===========================================================================
# E7  is the spectral shortlist lossless?  (exact pool optimum at K=1)
# ===========================================================================
def e7(pool=300, shortlist=30):
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"]]
        cands = mlx.candidates(G, meta, watched, pool=pool, seed=seed,
                               classes=("A", "B", "X"))
        t = time.time()
        vals = {}
        for (u, v, c) in cands:
            vals[(u, v, c)] = mlx.objective(mlx.add_edge(G, u, v, c,
                                                         meta["tau"]), watched)[0]
        exact_sec = time.time() - t
        best = max(vals, key=vals.get)
        # spectral shortlist on the supra-Fiedler vector
        w, V, nodes, idx = mlx.fiedler(G)
        f = V[:, 1]
        t = time.time()
        ranked = sorted(cands, key=lambda tt: -(f[idx[tt[0]]] - f[idx[tt[1]]]) ** 2)
        short = ranked[:shortlist]
        best_short = max(short, key=lambda tt: vals[tt])
        short_sec = time.time() - t + exact_sec * shortlist / len(cands)
        rank_of_best = ranked.index(best)
        rows.append(dict(seed=seed, n_cands=len(cands),
                         exact_best=float(vals[best]),
                         exact_best_class=best[2],
                         exact_sec=exact_sec,
                         shortlist_best=float(vals[best_short]),
                         shortlist_best_class=best_short[2],
                         shortlist_sec=short_sec,
                         contains_optimum=bool(best in short),
                         spectral_rank_of_optimum=int(rank_of_best),
                         gap=float(vals[best] - vals[best_short])))
        log("E7 seed", seed, "opt %.3f (%s) shortlist %.3f (%s) contains=%s rank=%d"
            % (vals[best], best[2], vals[best_short], best_short[2],
               best in short, rank_of_best))
    return rows


# ===========================================================================
# E6b  is the Kuramoto verdict an artefact of kicking the repaired corridor?
#      three kick patterns x the same four graphs
# ===========================================================================
def e6b(K=4):
    import mlx as _m
    rows = []
    for seed in SEEDS:
        G, meta = _m.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"]]
        graphs = {"base": G}
        H, _, _ = _m.greedy_fortify(G, meta, watched, K=K,
                                    classes=("A", "B", "X"), pool=300, seed=seed)
        graphs["curvature-greedy"] = H
        H2, _ = _m.ghosh_boyd_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        graphs["Ghosh-Boyd"] = H2
        rec = dict(seed=seed, variants={})
        for name, H in graphs.items():
            L, nodes, idx = _m.laplacian(H)
            patterns = {
                "layer-A community (the repaired corridor)":
                    np.array([1.0 if (u[0] == "A" and u[1] < 50) else 0.0
                              for u in nodes]),
                "layer-B community (the other layer)":
                    np.array([1.0 if (u[0] == "B" and u[1] < 50) else 0.0
                              for u in nodes]),
                "random half of all nodes":
                    (np.random.default_rng(seed).random(len(nodes)) < 0.5) * 1.0,
            }
            rec["variants"][name] = {}
            for pname, pat in patterns.items():
                t, r = _kur(H, pat, seed)
                rec["variants"][name][pname] = dict(t_resync=t, r_end=r)
            log("E6b seed", seed, name,
                {k: (None if v["t_resync"] is None else round(v["t_resync"], 2))
                 for k, v in rec["variants"][name].items()})
        rows.append(rec)
    return rows


def _kur(G, pattern, seed, Kc=2.0, kick=1.0, T=40.0, dt=0.01):
    import mlx as _m
    L, nodes, idx = _m.laplacian(G)
    Wm = np.diag(np.diag(L)) - L
    rng = np.random.default_rng(seed)
    theta = 0.01 * rng.standard_normal(len(nodes)) + kick * pattern

    def f(th):
        d = th[None, :] - th[:, None]
        return Kc * (Wm * np.sin(d)).sum(1)
    for s in range(int(T / dt)):
        k1 = f(theta); k2 = f(theta + 0.5 * dt * k1)
        k3 = f(theta + 0.5 * dt * k2); k4 = f(theta + dt * k3)
        theta = theta + dt / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)
        r = abs(np.exp(1j * theta).mean())
        if r > 0.99:
            return s * dt, float(r)
    return None, float(abs(np.exp(1j * theta).mean()))


# ===========================================================================
# E8   is the "dynamic hierarchy" the same as the geometric one?
# ===========================================================================
def e8():
    from scipy.stats import spearmanr
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        k = mlx.kappa_all(G)
        w0, nodes = mlx.shock_vector(G, lambda u: u[0] == "A" and u[1] < 50)
        edges = list(k.keys())
        kap, dl2, dgain = [], [], []
        lam0 = np.linalg.eigvalsh(mlx.laplacian(G)[0])[1]
        g0 = mlx.iss_gain(G, w0, nodes)
        t = time.time()
        for e in edges:
            H = G.copy(); H.remove_edge(*e)
            L, nds, idx = mlx.laplacian(H, nodes)
            lam, V = np.linalg.eigh(L)
            kap.append(k[e])
            dl2.append(float(lam[1] - lam0))            # negative = worse
            wz = w0 - w0.mean(); c = V.T @ wz
            g = float(np.linalg.norm(c[1:] / lam[1:]) / np.linalg.norm(wz))
            dgain.append(g - g0)                         # positive = worse
        sec = time.time() - t
        kap = np.array(kap); dl2 = np.array(dl2); dgain = np.array(dgain)
        top_k = set(np.argsort(kap)[:10])
        top_l2 = set(np.argsort(dl2)[:10])
        top_g = set(np.argsort(-dgain)[:10])
        rows.append(dict(seed=seed, E=len(edges), sec=sec,
                         spearman_kappa_dl2=float(spearmanr(kap, dl2).statistic),
                         spearman_kappa_dgain=float(spearmanr(kap, -dgain).statistic),
                         spearman_dl2_dgain=float(spearmanr(dl2, -dgain).statistic),
                         overlap_top10_kappa_dl2=len(top_k & top_l2),
                         overlap_top10_kappa_dgain=len(top_k & top_g),
                         worst_kappa_edge_layer=layer_of(edges[int(np.argmin(kap))]),
                         worst_dl2_edge_layer=layer_of(edges[int(np.argmin(dl2))]),
                         worst_dgain_edge_layer=layer_of(edges[int(np.argmax(dgain))])))
        log("E8 seed", seed, "spearman(kappa, dlambda2) %.3f  overlap top10 %d/10  (%.0fs)"
            % (rows[-1]["spearman_kappa_dl2"], rows[-1]["overlap_top10_kappa_dl2"], sec))
    return rows


# ===========================================================================
# E9   a direction-aware selector against the geometric and spectral ones
# ===========================================================================
def e9(K=4):
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"]]
        predA = lambda u: u[0] == "A" and u[1] < 50
        predB = lambda u: u[0] == "B" and u[1] < 50
        variants = {"base": G}
        H, _, _ = mlx.greedy_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["curvature-greedy"] = H
        H2, _ = mlx.ghosh_boyd_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["Ghosh-Boyd"] = H2
        t = time.time()
        H3, picks3, traj3 = mlx.iss_greedy_fortify(G, meta, predA, K=K, pool=300,
                                                   seed=seed, mode="gain")
        iss_sec = time.time() - t
        variants["ISS-greedy (shock in A)"] = H3
        H4, _ = mlx.random_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["random"] = H4
        rec = dict(seed=seed, iss_sec=iss_sec,
                   iss_picks=[[str(p[0]), str(p[1]), p[2]] for p in picks3],
                   variants={})
        for name, H in variants.items():
            wA, nds = mlx.shock_vector(H, predA)
            wB, _ = mlx.shock_vector(H, predB)
            lam2, lmax, rho = mlx.consensus_margin(H)
            kw = kget(mlx.kappa_edges(H, watched), meta["bridge_A"])
            tA, _ = mlx.kuramoto_resync(H, K=2.0, kick=1.0, seed=seed)
            tB, _ = _kur(H, np.array([1.0 if predB(u) else 0.0 for u in nds]), seed)
            rec["variants"][name] = dict(
                kappa_watched=kw, lambda2=lam2, rho=rho,
                worst_case_gain=1.0 / lam2,
                gain_A=mlx.iss_gain(H, wA, nds), gain_B=mlx.iss_gain(H, wB, nds),
                decay_A=mlx.decay_time(H, wA, nodes=nds),
                decay_B=mlx.decay_time(H, wB, nodes=nds),
                kuramoto_A=(None if np.isnan(tA) else float(tA)),
                kuramoto_B=tB)
            v = rec["variants"][name]
            log("E9 seed", seed, "%-24s l2=%.4f gA=%.2f gB=%.2f kurA=%s kurB=%s kappa=%.3f"
                % (name, v["lambda2"], v["gain_A"], v["gain_B"],
                   v["kuramoto_A"], v["kuramoto_B"], v["kappa_watched"]))
        rows.append(rec)
    return rows


# ===========================================================================
# E10  does the "localised Lyapunov ball" preserve the global ranking?
# ===========================================================================
def e10(pool=200):
    from scipy.stats import spearmanr
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        predA = lambda u: u[0] == "A" and u[1] < 50
        w0, nodes = mlx.shock_vector(G, predA)
        g0 = mlx.iss_gain(G, w0, nodes)
        cands = mlx.candidates(G, meta, [meta["bridge_A"]], pool=pool, seed=seed)
        glob, loc = [], []
        tg = time.time()
        for (u, v, c) in cands:
            H = mlx.add_edge(G, u, v, c, meta["tau"])
            wz, nds = mlx.shock_vector(H, predA)
            glob.append(g0 - mlx.iss_gain(H, wz, nds))
        tg = time.time() - tg
        tl = time.time()
        for (u, v, c) in cands:
            H = mlx.add_edge(G, u, v, c, meta["tau"])
            m = mlx.local_ball_gain(H, (u, v), predA, h=2, tau=meta["tau"])
            loc.append(np.nan if m is None else m)
        tl = time.time() - tl
        glob = np.array(glob); loc = np.array(loc)
        ok = ~np.isnan(loc)
        rho = float(spearmanr(glob[ok], loc[ok]).statistic)
        best_glob = int(np.argmax(glob))
        top_loc = set(np.argsort(-loc[ok])[:20])
        rows.append(dict(seed=seed, n=len(cands), spearman=rho,
                         global_sec=tg, local_sec=tl,
                         speedup=tg / max(tl, 1e-9),
                         best_global_in_local_top20=bool(best_glob in top_loc),
                         rank_of_global_best_under_local=int(
                             np.where(np.argsort(-loc[ok]) == best_glob)[0][0])
                         if best_glob < ok.sum() else None))
        log("E10 seed", seed, "spearman(global, local ball) %.3f  rank of global best %s"
            % (rho, rows[-1]["rank_of_global_best_under_local"]))
    return rows


# ===========================================================================
# E11  the promised guarantee: linear bound versus measured nonlinear recovery
# ===========================================================================
def e11():
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"]]
        predA = lambda u: u[0] == "A" and u[1] < 50
        variants = {"base": G}
        H, _, _ = mlx.greedy_fortify(G, meta, watched, K=4, pool=300, seed=seed)
        variants["curvature-greedy"] = H
        H2, _ = mlx.ghosh_boyd_fortify(G, meta, watched, K=4, pool=300, seed=seed)
        variants["Ghosh-Boyd"] = H2
        rec = dict(seed=seed, variants={})
        for name, Hh in variants.items():
            w0, nds = mlx.shock_vector(Hh, predA)
            lam2 = mlx.consensus_margin(Hh)[0]
            worst_bound = float(np.log(1 / 0.01) / lam2)      # 1/lambda_2 bound
            exact = mlx.decay_time(Hh, w0, nodes=nds)          # this direction
            tA, _ = mlx.kuramoto_resync(Hh, K=2.0, kick=1.0, seed=seed)
            rec["variants"][name] = dict(
                worst_case_bound=worst_bound, direction_exact=exact,
                kuramoto_measured=(None if np.isnan(tA) else float(tA)),
                bound_over_exact=worst_bound / exact,
                exact_over_kuramoto=(None if np.isnan(tA) else exact / (2.0 * tA)))
            log("E11 seed", seed, "%-18s bound %.1f  exact %.1f  kuramoto %.2f"
                % (name, worst_bound, exact, tA))
        rows.append(rec)
    return rows


# ===========================================================================
# E12  the equilibrium is the modelling choice: consensus vs grounded (leaky)
# ===========================================================================
def e12(K=4):
    from scipy.stats import spearmanr
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        rng = np.random.default_rng(seed)
        absorbing = [("A", int(i)) for i in rng.choice(np.arange(50, 100), 8,
                                                       replace=False)]
        watched = [meta["bridge_A"]]
        variants = {"base": G}
        H, _, _ = mlx.greedy_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["curvature-greedy"] = H
        H2, _ = mlx.ghosh_boyd_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["Ghosh-Boyd"] = H2
        H3, _, _ = mlx.iss_greedy_fortify(G, meta,
                                          lambda u: u[0] == "A" and u[1] < 50,
                                          K=K, pool=300, seed=seed)
        variants["ISS-greedy"] = H3
        rec = dict(seed=seed, absorbing=[str(a) for a in absorbing], variants={})
        for name, Hh in variants.items():
            lam2 = mlx.consensus_margin(Hh)[0]
            mu = mlx.grounded_margin(Hh, absorbing)
            rec["variants"][name] = dict(lambda2=lam2, grounded_margin=mu,
                                         consensus_halflife=float(np.log(2) / lam2),
                                         grounded_halflife=float(np.log(2) / mu))
            log("E12 seed", seed, "%-18s l2 %.4f  grounded mu %.4f  ratio %.2f"
                % (name, lam2, mu, mu / lam2))
        rows.append(rec)
    return rows


# ===========================================================================
# E13  the same edges that speed recovery speed contagion
# ===========================================================================
def e13(K=4):
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"]]
        predA = lambda u: u[0] == "A" and u[1] < 50
        variants = {"base": G}
        H, _, _ = mlx.greedy_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["curvature-greedy"] = H
        H2, _ = mlx.ghosh_boyd_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["Ghosh-Boyd"] = H2
        rec = dict(seed=seed, variants={})
        for name, Hh in variants.items():
            w0, nds = mlx.shock_vector(Hh, predA)
            far = np.array([1.0 if (u[0] == "A" and u[1] >= 50) else 0.0
                            for u in nds])
            other = np.array([1.0 if u[0] == "B" else 0.0 for u in nds])
            rec["variants"][name] = dict(
                decay=mlx.decay_time(Hh, w0, nodes=nds),
                cross_same_layer=mlx.crossing_time(Hh, w0, far, nodes=nds),
                cross_other_layer=mlx.crossing_time(Hh, w0, other, nodes=nds),
                lambda2=mlx.consensus_margin(Hh)[0])
            v = rec["variants"][name]
            log("E13 seed", seed, "%-18s decay %.1f  cross(same) %.2f  cross(other) %.2f"
                % (name, v["decay"], v["cross_same_layer"], v["cross_other_layer"]))
        rows.append(rec)
    return rows


# ===========================================================================
# E14  the price of lambda_2: lambda_max, and the delay margin it destroys
# ===========================================================================
def e14(K=4):
    rows = []
    for seed in SEEDS:
        G, meta = mlx.multiplex(seed=seed, tau=1.0)
        watched = [meta["bridge_A"]]
        variants = {"base": G}
        H, _, _ = mlx.greedy_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["curvature-greedy"] = H
        H2, _ = mlx.ghosh_boyd_fortify(G, meta, watched, K=K, pool=300, seed=seed)
        variants["Ghosh-Boyd"] = H2
        H3, _, _ = mlx.iss_greedy_fortify(G, meta,
                                          lambda u: u[0] == "A" and u[1] < 50,
                                          K=K, pool=300, seed=seed)
        variants["ISS-greedy"] = H3
        rec = dict(seed=seed, variants={})
        for name, Hh in variants.items():
            lam2, lmax, rho = mlx.consensus_margin(Hh)
            rec["variants"][name] = dict(
                lambda2=lam2, lambda_max=lmax,
                delay_margin=float(np.pi / (2 * lmax)),   # Olfati-Saber & Murray
                condition=lmax / lam2)
            log("E14 seed", seed, "%-18s l2 %.4f  lmax %.3f  delay margin %.4f"
                % (name, lam2, lmax, rec["variants"][name]["delay_margin"]))
        rows.append(rec)
    return rows


if __name__ == "__main__":
    which = sys.argv[1:] or ["e1", "e1b", "e2", "e3", "e4", "e5", "e6", "e7"]
    fns = dict(e1=e1, e1b=e1b, e2=e2, e4b=e4b, e6b=e6b, e8=e8, e9=e9, e10=e10, e11=e11, e12=e12, e13=e13, e14=e14, e3=e3, e4=e4, e5=e5, e6=e6, e7=e7)
    for name in which:
        log("=== running", name)
        OUT[name] = fns[name]()
        with open("results_%s.json" % name, "w") as fh:
            json.dump(OUT[name], fh, indent=1)
    with open("results.json", "w") as fh:
        json.dump(OUT, fh, indent=1)
    log("done")




