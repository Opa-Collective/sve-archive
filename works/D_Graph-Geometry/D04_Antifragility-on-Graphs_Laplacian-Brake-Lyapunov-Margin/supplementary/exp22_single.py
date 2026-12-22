"""
exp22_single.py -- one graph, three terms.  Measurements behind Note #5.

S1  the identity check (brake and dissipation are one form)
S2  how many independent instruments are there? (score correlation matrix)
S3  the three-term greedy over a (gamma, beta) grid
S4  the alignment sweep: when is the feasible set non-empty?
S5  the cheap selector the algebra implies
S6  the cascade audit on a single graph
S7  the closed loop with a signal on it

Run: python3 exp22_single.py            (~12 min, 1 vCPU)
"""
import json, time, sys
import numpy as np
import networkx as nx
from scipy.stats import spearmanr
import lyap1, mlx

SEEDS = [1, 2, 3]
T0 = time.time()
OUT = {}


def log(*a):
    print("[%6.1fs]" % (time.time() - T0), *a, flush=True)


def family(name, seed):
    if name == "blocks":
        G, meta = lyap1.two_country_blocks(seed=seed)
        X, lab = lyap1.block_signal(G, meta, noise=5.0, seed=seed)
    else:
        G, meta = lyap1.interbank(seed=seed)
        meta["block"] = (meta["community"] * 2 +
                         (np.arange(G.number_of_nodes()) % 200 >= 20)).astype(int)
        X, lab = lyap1.block_signal(G, meta, noise=5.0, seed=seed)
    return G, meta, X, lab


# ===========================================================================
def s1():
    """Exact check: for an added edge, d(Dirichlet energy of X) = ||x_u-x_v||^2
    and d(dissipation at w) = (w_u-w_v)^2, both exactly, no linearisation."""
    rows = []
    for seed in SEEDS:
        G, meta, X, lab = family("blocks", seed)
        w = lyap1.systemic_shock(G, meta)
        cands = lyap1.candidate_pool(G, meta, meta["bridges"], pool=30, seed=seed)
        sc = {t["edge"]: t for t in lyap1.edge_scores(G, cands, X, w)}
        n0 = lyap1.consensus_numbers(G, X, w)
        err_b, err_d = [], []
        for e in cands:
            n1 = lyap1.consensus_numbers(lyap1.add_edge(G, *e), X, w)
            err_b.append(abs((n1["energy"] - n0["energy"]) - sc[e]["brake"]))
            err_d.append(abs((n1["dissipation"] - n0["dissipation"])
                             - sc[e]["dissipation"]))
        rows.append(dict(seed=seed, n=len(cands),
                         max_abs_error_brake=float(max(err_b)),
                         max_abs_error_dissipation=float(max(err_d))))
        log("S1 seed", seed, "max |error| brake %.2e  dissipation %.2e"
            % (rows[-1]["max_abs_error_brake"],
               rows[-1]["max_abs_error_dissipation"]))
    return rows


# ===========================================================================
def s2(pool=200):
    """Spearman correlation matrix of every instrument over the candidate pool."""
    rows = []
    for fam in ("blocks", "interbank"):
        for seed in SEEDS:
            G, meta, X, lab = family(fam, seed)
            wsys = lyap1.systemic_shock(G, meta)
            wloc = lyap1.local_shock(G, meta, seed=seed)
            cands = lyap1.candidate_pool(G, meta, meta["bridges"], pool=pool,
                                         seed=seed)
            base = lyap1.kappa_watched(G, meta["bridges"])
            t = time.time()
            dk = np.array([lyap1.kappa_watched(lyap1.add_edge(G, *e),
                                               meta["bridges"]) - base
                           for e in cands])
            kappa_sec = time.time() - t
            ssys = lyap1.edge_scores(G, cands, X, wsys)
            sloc = lyap1.edge_scores(G, cands, X, wloc)
            cols = {
                "dkappa": dk,
                "ghosh_boyd": np.array([t_["ghosh_boyd"] for t_ in ssys]),
                "brake(neg)": -np.array([t_["brake"] for t_ in ssys]),
                "dissip(systemic)": np.array([t_["dissipation"] for t_ in ssys]),
                "dissip(local)": np.array([t_["dissipation"] for t_ in sloc]),
                "iss(systemic)": np.array([t_["iss"] for t_ in ssys]),
                "iss(local)": np.array([t_["iss"] for t_ in sloc]),
            }
            keys = list(cols)
            M = np.zeros((len(keys), len(keys)))
            for i, a in enumerate(keys):
                for j, b in enumerate(keys):
                    M[i, j] = spearmanr(cols[a], cols[b]).statistic
            rows.append(dict(family=fam, seed=seed, n=len(cands), keys=keys,
                             corr=M.tolist(), kappa_sec=kappa_sec,
                             frac_positive_dk=float((dk > 1e-9).mean())))
            log("S2", fam, seed,
                "corr(dkappa, GB) %.2f | corr(dkappa, -brake) %.2f | "
                "corr(GB, -brake) %.2f | corr(GB, dissip_sys) %.2f"
                % (M[0, 1], M[0, 2], M[1, 2], M[1, 3]))
    return rows


# ===========================================================================
def s3(K=3, pool=150):
    """The (gamma, beta) grid: what each weighting actually buys."""
    grid_g = [0.0, 0.5, 2.0]
    grid_b = [0.0, 0.5, 2.0]
    rows = []
    for seed in SEEDS:
        G, meta, X, lab = family("blocks", seed)
        w = lyap1.systemic_shock(G, meta)
        base = dict(kappa=lyap1.kappa_watched(G, meta["bridges"]),
                    **lyap1.consensus_numbers(G, X, w))
        base["acc"] = lyap1.propagation_accuracy(G, X, lab, frac=0.2,
                                                 seed=seed)[0]
        rec = dict(seed=seed, base=base, cells=[])
        for g in grid_g:
            for b in grid_b:
                H, picks, traj, lg = lyap1.three_term_greedy(
                    G, meta, meta["bridges"], X, w, K=K, gamma=g, beta=b,
                    pool=pool, seed=seed, record=True)
                n = lyap1.consensus_numbers(H, X, w)
                acc = lyap1.propagation_accuracy(H, X, lab, frac=0.2, seed=seed)
                rec["cells"].append(dict(
                    gamma=g, beta=b,
                    kappa=lyap1.kappa_watched(H, meta["bridges"]),
                    lambda2=n["lambda2"], iss_gain=n["iss_gain"],
                    energy_ratio=n["energy"] / base["energy"],
                    acc=acc[0], acc_sd=acc[1],
                    steps=lg))
                c = rec["cells"][-1]
                log("S3 seed", seed, "g=%.1f b=%.1f -> kappa %.3f  l2 %.4f  "
                    "energy x%.3f  acc %.3f" % (g, b, c["kappa"], c["lambda2"],
                                                c["energy_ratio"], c["acc"]))
        rows.append(rec)
    return rows


# ===========================================================================
def s4(pool=200):
    """Two knobs: theta rotates the signal onto the shock direction, noise
    buries it.  Plus the denoised brake."""
    rows = []
    for seed in SEEDS:
        G, meta = lyap1.two_country_blocks(seed=seed)
        w = lyap1.systemic_shock(G, meta)
        base = lyap1.kappa_watched(G, meta["bridges"])
        cands = lyap1.candidate_pool(G, meta, meta["bridges"], pool=pool,
                                     seed=seed)
        dk = np.array([lyap1.kappa_watched(lyap1.add_edge(G, *e_),
                                           meta["bridges"]) - base
                       for e_ in cands])
        for noise in (0.5, 2.0, 5.0):
            for theta in (0.0, 0.5, 1.0):
                X, lab = lyap1.signal_theta(G, meta, theta=theta, noise=noise,
                                            seed=seed)
                Z = lyap1.smooth_features(G, X, steps=3)
                sc = lyap1.edge_scores(G, cands, X, w)
                scz = lyap1.edge_scores(G, cands, Z, w)
                brake = np.array([t["brake"] for t in sc])
                brake_s = np.array([t["brake"] for t in scz])
                diss = np.array([t["dissipation"] for t in sc])
                gb = np.array([t["ghosh_boyd"] for t in sc])
                feas = (dk > 0) & (brake <= np.median(brake)) & (diss > 0)
                feas_s = (dk > 0) & (brake_s <= np.median(brake_s)) & (diss > 0)
                rows.append(dict(
                    seed=seed, theta=theta, noise=noise, n=len(cands),
                    corr_brake_dissip=float(spearmanr(-brake, diss).statistic),
                    corr_brake_dissip_smoothed=float(
                        spearmanr(-brake_s, diss).statistic),
                    corr_brake_gb=float(spearmanr(-brake, gb).statistic),
                    corr_brake_dk=float(spearmanr(-brake, dk).statistic),
                    frac_feasible=float(feas.mean()),
                    frac_feasible_smoothed=float(feas_s.mean()),
                    best_dk=float(dk.max()),
                    price_of_brake=(float(1 - dk[feas].max() / dk.max())
                                    if feas.any() and dk.max() > 0 else None),
                    price_of_brake_smoothed=(
                        float(1 - dk[feas_s].max() / dk.max())
                        if feas_s.any() and dk.max() > 0 else None),
                    acc_base=lyap1.propagation_accuracy(G, X, lab, frac=0.2,
                                                        seed=seed)[0]))
                r = rows[-1]
                log("S4 seed", seed, "noise %.1f theta %.1f | corr(-brake,diss) "
                    "raw %+.2f smoothed %+.2f | feasible %.0f%% | price %s"
                    % (noise, theta, r["corr_brake_dissip"],
                       r["corr_brake_dissip_smoothed"],
                       100 * r["frac_feasible"],
                       None if r["price_of_brake"] is None
                       else round(r["price_of_brake"], 2)))
    return rows


# ===========================================================================
def s5(K=3, pool=150):
    """The cheap ratio selector the algebra implies, against the exact ones."""
    rows = []
    for seed in SEEDS:
        G, meta, X, lab = family("blocks", seed)
        w = lyap1.systemic_shock(G, meta)
        base = dict(kappa=lyap1.kappa_watched(G, meta["bridges"]),
                    **lyap1.consensus_numbers(G, X, w))
        base["acc"] = lyap1.propagation_accuracy(G, X, lab, frac=0.2, seed=seed)[0]
        variants = {}
        t = time.time()
        H, p, tr = lyap1.three_term_greedy(G, meta, meta["bridges"], X, w, K=K,
                                           gamma=0.0, beta=0.0, pool=pool,
                                           seed=seed)
        variants["curvature-greedy (exact)"] = (H, time.time() - t)
        t = time.time()
        H, p, tr = lyap1.three_term_greedy(G, meta, meta["bridges"], X, w, K=K,
                                           gamma=1.0, beta=1.0, pool=pool,
                                           seed=seed)
        variants["three-term (exact)"] = (H, time.time() - t)
        Z = lyap1.smooth_features(G, X, steps=3)
        t = time.time()
        H, p, tr = lyap1.three_term_greedy(G, meta, meta["bridges"], Z, w, K=K,
                                           gamma=1.0, beta=1.0, pool=pool,
                                           seed=seed)
        variants["three-term (smoothed brake)"] = (H, time.time() - t)
        for key in ("ghosh_boyd", "dissipation", "iss"):
            t = time.time()
            H, p = lyap1.single_score_greedy(G, meta, meta["bridges"], X, w,
                                             key, K=K, pool=pool, seed=seed)
            variants[key + "-greedy"] = (H, time.time() - t)
        t = time.time()
        H, p = lyap1.cheap_ratio_greedy(G, meta, meta["bridges"], X, w, K=K,
                                        pool=pool, seed=seed)
        variants["ratio (dissip/brake)"] = (H, time.time() - t)
        rec = dict(seed=seed, base=base, variants={})
        for name, (H, sec) in variants.items():
            n = lyap1.consensus_numbers(H, X, w)
            acc = lyap1.propagation_accuracy(H, X, lab, frac=0.2, seed=seed)
            rec["variants"][name] = dict(
                kappa=lyap1.kappa_watched(H, meta["bridges"]),
                lambda2=n["lambda2"], iss_gain=n["iss_gain"],
                energy_ratio=n["energy"] / base["energy"],
                acc=acc[0], sec=sec)
            v = rec["variants"][name]
            log("S5 seed", seed, "%-26s kappa %.3f l2 %.4f gain %.2f "
                "energy x%.3f acc %.3f (%.1fs)"
                % (name, v["kappa"], v["lambda2"], v["iss_gain"],
                   v["energy_ratio"], v["acc"], sec))
        rows.append(rec)
    return rows


# ===========================================================================
def s6(pool=200, short=20):
    """Cascade audit on a single graph: does a cheap shortlist keep the
    three-term optimum?"""
    rows = []
    for seed in SEEDS:
        G, meta, X, lab = family("blocks", seed)
        w = lyap1.systemic_shock(G, meta)
        cands = lyap1.candidate_pool(G, meta, meta["bridges"], pool=pool,
                                     seed=seed)
        sc = {t["edge"]: t for t in lyap1.edge_scores(G, cands, X, w)}
        base = lyap1.kappa_watched(G, meta["bridges"])
        t = time.time()
        dk = {e: lyap1.kappa_watched(lyap1.add_edge(G, *e), meta["bridges"])
              - base for e in cands}
        exact_sec = time.time() - t
        mk = max(max(dk.values()), 1e-12)
        mb = np.median([sc[e]["brake"] for e in cands]) + 1e-12
        md = np.median([sc[e]["dissipation"] for e in cands]) + 1e-12
        obj = {e: dk[e] - (mk / mb) * sc[e]["brake"]
               + (mk / md) * sc[e]["dissipation"] for e in cands}
        opt = max(obj, key=obj.get)
        screens = {
            "spectral (Fiedler)": sorted(cands, key=lambda e: -sc[e]["ghosh_boyd"]),
            "similarity (brake)": sorted(cands, key=lambda e: sc[e]["brake"]),
            "ratio (dissip/brake)": sorted(cands, key=lambda e: -sc[e]["ratio"]),
            "random": list(np.random.default_rng(seed).permutation(
                np.arange(len(cands)))),
        }
        rec = dict(seed=seed, n=len(cands), exact_sec=exact_sec,
                   optimum_value=float(obj[opt]), screens={})
        for name, order in screens.items():
            if name == "random":
                ordered = [cands[i] for i in order]
            else:
                ordered = order
            rank = ordered.index(opt)
            best_in_short = max(ordered[:short], key=lambda e: obj[e])
            rec["screens"][name] = dict(
                rank_of_optimum=int(rank),
                contains=bool(rank < short),
                best_in_shortlist=float(obj[best_in_short]),
                regret=float(obj[opt] - obj[best_in_short]))
            log("S6 seed", seed, "%-22s rank of optimum %3d/%d  regret %.3f"
                % (name, rank, len(cands), rec["screens"][name]["regret"]))
        rows.append(rec)
    return rows


# ===========================================================================
def s7(rounds=8, pool=50):
    """Closed loop with a signal on the graph."""
    rows = []
    for seed in SEEDS[:2]:
        G, meta, X, lab = family("blocks", seed)
        w = lyap1.systemic_shock(G, meta)
        base_acc = lyap1.propagation_accuracy(G, X, lab, frac=0.2, seed=seed)[0]
        base_n = lyap1.consensus_numbers(G, X, w)
        rec = dict(seed=seed, base_acc=base_acc,
                   base_kappa=lyap1.kappa_watched(G, meta["bridges"]),
                   base_lambda2=base_n["lambda2"], policies={})
        for policy in ("none", "random", "spectral", "curvature", "ratio"):
            t = time.time()
            H, hist = lyap1.self_heal(G, meta, meta["bridges"], X, lab, w,
                                      rounds=rounds, shock_size=3, budget=2,
                                      policy=policy, seed=seed, pool=pool)
            rec["policies"][policy] = dict(history=hist, sec=time.time() - t,
                                           end=hist[-1])
            e = hist[-1]
            log("S7 seed", seed, "%-10s end: kappa %s  l2 %.4f  energy %.0f  "
                "acc %.3f  lcc %.3f  (%.0fs)"
                % (policy, None if e["kappa"] is None else round(e["kappa"], 3),
                   e["lambda2"], e["energy"], e["acc"], e["lcc"],
                   rec["policies"][policy]["sec"]))
        rows.append(rec)
    return rows


if __name__ == "__main__":
    which = sys.argv[1:] or ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]
    fns = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)
    for name in which:
        log("=== running", name)
        OUT[name] = fns[name]()
        json.dump(OUT[name], open("single_%s.json" % name, "w"), indent=1)
    log("done")
