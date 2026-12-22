"""Verify the tabular-multivector identities used in Part II, then draw
the four figures.

Identities checked (2000 random tables each, plus structured cases):

  I1  scalar part of the row geometric product == linear kernel  (X X^T)
  I2  ||x_i ^ x_k||^2 == ||x_i||^2 ||x_k||^2 - <x_i, x_k>^2      (per pair)
  I3  total bivector energy == 1/2 [ (tr G)^2 - ||G||_F^2 ],  G = X X^T
                            == e_2(lambda),  lambda = eig(X^T X)
  I4  normalized energy     == 1 - ||lambda||_2^2 / ||lambda||_1^2
                            == 1 - 1/PR  (inverse participation ratio)

Figures:
  fig2_readings.pdf   one generator picture, read as operator and as table
  fig2_indices.pdf    sample-sample vs feature-feature contraction
  fig2_layers.pdf     discrete (functorial) layer vs continuous (Clifford) layer
  fig2_bivector.pdf   measured: the energy identity and what it measures
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle, Rectangle

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "mathtext.fontset": "cm",
    "font.size": 10,
    "axes.linewidth": 0.7,
})

BLUE = "#2b5f8a"
ORANGE = "#b85c2e"
GRAY = "#6b6b6b"
LIGHT = "#d9d9d9"


# ---------------------------------------------------------------------------
# Reference implementations, deliberately written the "multivector way"
# (mirrors lie_tbl_multivector.rs) so the identities are tested, not assumed.
# ---------------------------------------------------------------------------
def geometric_product(a, b):
    """Scalar (grade-0) and bivector (grade-2) parts of a * b."""
    scalar = float(np.dot(a, b))
    d = len(a)
    biv = [a[j] * b[k] - a[k] * b[j] for j in range(d) for k in range(j + 1, d)]
    return scalar, np.array(biv)


def row_scalar_gram(X):
    n = X.shape[0]
    return np.array([[geometric_product(X[i], X[k])[0] for k in range(n)]
                     for i in range(n)])


def total_bivector_energy(X):
    """O(n^2 d^2) definition, exactly as the Rust prototype computes it."""
    n = X.shape[0]
    total = 0.0
    for i in range(n):
        for k in range(i + 1, n):
            total += float(np.sum(geometric_product(X[i], X[k])[1] ** 2))
    return total


def closed_form_energy(X):
    """O(n d^2) closed form proved in Section 5."""
    G2 = X.T @ X                      # d x d, cheap when d << n
    tr = np.trace(G2)
    return 0.5 * (tr * tr - float(np.sum(G2 * G2)))


rng = np.random.default_rng(17)
max_rel = 0.0
for _ in range(2000):
    n = int(rng.integers(2, 11))
    d = int(rng.integers(2, 8))
    X = rng.normal(size=(n, d)) * rng.uniform(0.2, 4.0)

    # I1: scalar part is exactly the linear kernel
    assert np.abs(row_scalar_gram(X) - X @ X.T).max() < 1e-9

    # I2: per-pair wedge identity (the same identity Part I uses for twist)
    for _ in range(3):
        i, k = rng.integers(0, n), rng.integers(0, n)
        _, biv = geometric_product(X[i], X[k])
        lhs = float(np.sum(biv ** 2))
        rhs = float(X[i] @ X[i]) * float(X[k] @ X[k]) - float(X[i] @ X[k]) ** 2
        assert abs(lhs - rhs) < 1e-8 * max(1.0, abs(rhs))

    # I3: closed form via the Gram matrix and via the covariance spectrum
    naive = total_bivector_energy(X)
    closed = closed_form_energy(X)
    lam = np.linalg.eigvalsh(X.T @ X)
    e2 = 0.5 * (lam.sum() ** 2 - float(np.sum(lam ** 2)))
    scale = max(1.0, abs(naive))
    max_rel = max(max_rel, abs(naive - closed) / scale, abs(naive - e2) / scale)
    assert abs(naive - closed) < 1e-7 * scale
    assert abs(naive - e2) < 1e-7 * scale

    # I4: normalized energy is one minus the inverse participation ratio
    lam1, lam2 = lam.sum(), float(np.sum(lam ** 2))
    if lam1 > 1e-12:
        assert abs(2 * naive / (lam1 ** 2) - (1 - lam2 / lam1 ** 2)) < 1e-7

# I5/I6/I7: the column-side identities used for CliffordGramMatrix (0.30.4)
def wedge_energy(vectors):
    m = len(vectors)
    return sum(float(vectors[i] @ vectors[i]) * float(vectors[k] @ vectors[k])
               - float(vectors[i] @ vectors[k]) ** 2
               for i in range(m) for k in range(i + 1, m))


for _ in range(500):
    n = int(rng.integers(2, 12))
    d = int(rng.integers(2, 8))
    X = rng.normal(size=(n, d)) * rng.uniform(0.2, 3.0)
    C = X.T @ X
    # I5: wedging rows and wedging columns give the same total energy
    Er, Ec = wedge_energy(list(X)), wedge_energy(list(X.T))
    assert abs(Er - Ec) <= 1e-7 * max(1.0, abs(Er))
    # I6: each pairwise column wedge norm is a function of the scalar part alone
    for j in range(d):
        for k in range(d):
            lhs = C[j, j] * C[k, k] - C[j, k] ** 2
            rhs = wedge_energy([X[:, j], X[:, k]])
            assert abs(lhs - rhs) <= 1e-7 * max(1.0, abs(lhs))
    # I7: rho = ||bivector||_F^2 / ||scalar||_F^2 = PR - 1
    B = np.sqrt(np.maximum(np.outer(np.diag(C), np.diag(C)) - C * C, 0.0))
    rho = float(np.sum(B * B)) / float(np.sum(C * C))
    lam = np.linalg.eigvalsh(C)
    PR = lam.sum() ** 2 / float(np.sum(lam ** 2))
    assert abs(rho - (PR - 1.0)) <= 1e-7 * max(1.0, PR)
print("Column-side identities (row/column energy equality, wedge-from-Gram, "
      "rho = PR - 1) verified on 500 random tables.")

# rank-1 tables have exactly zero bivector energy
base = rng.normal(size=6)
X1 = np.outer(rng.normal(size=25), base)
assert total_bivector_energy(X1) < 1e-16 * max(1.0, float(np.sum(X1 ** 2)) ** 2)
print(f"Tabular multivector identities verified on 2000 random tables "
      f"(max relative deviation {max_rel:.2e}).")


# ---------------------------------------------------------------------------
# Figure 1: one generator picture, two readings
# ---------------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.9))

# (a) Part I: operator between two generator families
ys = np.linspace(0.86, 0.14, 5)
for y in ys:
    ax1.add_patch(Circle((0.18, y), 0.030, facecolor=BLUE, edgecolor="none"))
    ax1.add_patch(Circle((0.82, y), 0.030, facecolor=ORANGE, edgecolor="none"))
rng2 = np.random.default_rng(4)
for i, y in enumerate(ys):
    for k, y2 in enumerate(ys):
        if rng2.random() < 0.42:
            ax1.plot([0.21, 0.79], [y, y2], color=LIGHT, lw=0.8, zorder=1)
ax1.text(0.18, 0.99, r"rows $e_i$", ha="center", fontsize=8.4, color=BLUE)
ax1.text(0.82, 0.99, r"columns $f_j$", ha="center", fontsize=8.4, color=ORANGE)
ax1.text(0.5, 0.035, r"$A=\sum_{ij} a_{ij}\, e_i \otimes f_j$", ha="center",
         fontsize=9.5)
ax1.set_xlim(0, 1); ax1.set_ylim(0, 1.08)
ax1.set_aspect("equal"); ax1.axis("off")
ax1.set_title("(a) Part I: an operator couples two families", fontsize=9.3, pad=3)

# (b) Part II: columns are the generators, rows are points
ax2.set_xlim(-0.05, 1.05); ax2.set_ylim(-0.14, 1.02)
ax2.set_aspect("equal")
o = np.array([0.18, 0.20])
axes = {r"$e_1$": np.array([0.72, 0.0]), r"$e_2$": np.array([0.0, 0.62]),
        r"$e_3$": np.array([0.30, 0.20])}
for lab, v in axes.items():
    ax2.add_patch(FancyArrowPatch(o, o + v, arrowstyle="-|>", mutation_scale=8,
                                  color=ORANGE, lw=1.1, shrinkA=0, shrinkB=0))
    ax2.text(*(o + v * 1.10), lab, fontsize=8.6, color=ORANGE, ha="center")
pts = o + np.array([[0.30, 0.42], [0.48, 0.26], [0.22, 0.60], [0.55, 0.50],
                    [0.38, 0.14]])
for p in pts:
    ax2.plot([o[0], p[0]], [o[1], p[1]], color=LIGHT, lw=0.8, zorder=1)
    ax2.plot(*p, marker="o", ms=4.4, color=BLUE, zorder=3)
ax2.text(0.5, -0.06, r"$x_i=\sum_j x_{ij}\, e_j$  (one row $=$ one grade-1 multivector)",
         ha="center", fontsize=8.8)
ax2.axis("off")
ax2.set_title("(b) Part II: a table lives in one family", fontsize=9.3, pad=3)

fig.tight_layout()
fig.savefig("figs/fig2_readings.pdf", bbox_inches="tight")
plt.close(fig)
print("fig2_readings.pdf written.")


# ---------------------------------------------------------------------------
# Figure 2: which pair of indices gets contracted
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.0, 3.25))


def grid(x0, y0, w, h, rows, cols, col, alpha=0.13, lw=0.6):
    ax.add_patch(Rectangle((x0, y0), w, h, facecolor=col, alpha=alpha,
                           edgecolor=col, lw=1.0, zorder=2))
    for r in range(1, rows):
        ax.plot([x0, x0 + w], [y0 + h * r / rows] * 2, color=col, lw=lw,
                alpha=0.45, zorder=3)
    for c in range(1, cols):
        ax.plot([x0 + w * c / cols] * 2, [y0, y0 + h], color=col, lw=lw,
                alpha=0.45, zorder=3)


# centre: the data table
grid(0.415, 0.30, 0.17, 0.44, 6, 3, GRAY, alpha=0.10)
ax.text(0.50, 0.78, r"$X$  ($n$ rows $\times$ $d$ columns)", ha="center",
        fontsize=9.0)
ax.text(0.395, 0.52, r"$n$", ha="right", va="center", fontsize=8.4, color=GRAY)
ax.text(0.50, 0.265, r"$d$", ha="center", va="top", fontsize=8.4, color=GRAY)

# left: sample-sample
grid(0.055, 0.365, 0.26, 0.31, 6, 6, BLUE)
ax.text(0.185, 0.71, r"$X X^{\mathsf{T}}$  ($n\times n$)", ha="center", fontsize=9.0,
        color=BLUE)
ax.text(0.185, 0.315, "sample$\\,$–$\\,$sample\n"
        r"$\langle x_i, x_k\rangle=\sum_j x_{ij}x_{kj}$",
        ha="center", va="top", fontsize=8.2, color=BLUE, linespacing=1.3)
ax.text(0.185, 0.185, "= scalar part of the ROW geometric\nproduct = the linear kernel",
        ha="center", va="top", fontsize=7.8, color=GRAY, linespacing=1.25)

# right: feature-feature
grid(0.70, 0.415, 0.185, 0.215, 3, 3, ORANGE)
ax.text(0.7925, 0.665, r"$X^{\mathsf{T}} X$  ($d\times d$)", ha="center",
        fontsize=9.0, color=ORANGE)
ax.text(0.7925, 0.375, "feature$\\,$–$\\,$feature\n"
        r"$\sum_i x_{ij}x_{ik}$", ha="center", va="top", fontsize=8.2,
        color=ORANGE, linespacing=1.3)
ax.text(0.7925, 0.185, "= scalar part of the COLUMN geometric\nproduct "
        "(CliffordGramMatrix)", ha="center", va="top",
        fontsize=7.8, color=GRAY, linespacing=1.25)

for p, q, col, lab in [((0.410, 0.52), (0.325, 0.52), BLUE, r"contract over $j$"),
                       ((0.590, 0.52), (0.692, 0.52), ORANGE, r"contract over $i$")]:
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=10,
                                 color=col, lw=1.2, shrinkA=0, shrinkB=0))
    ax.text((p[0] + q[0]) / 2, 0.555, lab, ha="center", fontsize=7.8, color=col)

ax.text(0.50, 0.055, "Which family you wedge decides which contraction you get. "
        "Rows give sample$\\,$-$\\,$sample structure;\nthe feature$\\,$-$\\,$feature object the "
        "normal equations need is the product of COLUMNS.",
        ha="center", va="top", fontsize=8.4, linespacing=1.3)
ax.set_xlim(0, 1); ax.set_ylim(-0.06, 0.85); ax.axis("off")
fig.tight_layout()
fig.savefig("figs/fig2_indices.pdf", bbox_inches="tight")
plt.close(fig)
print("fig2_indices.pdf written.")


# ---------------------------------------------------------------------------
# Figure 3: two layers, one schema
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.0, 3.4))


def panel(x, y, w, h, title, col, items, fs=7.7):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.006,rounding_size=0.014",
                                facecolor=col, alpha=0.075, edgecolor=col,
                                lw=1.0, zorder=1))
    ax.text(x + w / 2, y + h - 0.045, title, ha="center", fontsize=9.0, color=col)
    for k, it in enumerate(items):
        ax.text(x + 0.022, y + h - 0.115 - 0.062 * k, it, ha="left", va="top",
                fontsize=fs, linespacing=1.2)


panel(0.005, 0.30, 0.465, 0.60, "discrete layer  (keys, sets)", BLUE, [
    r"schema $=$ category, instance $=$ functor",
    r"$\mathrm{JOIN}$ $=$ pullback (fibre product)",
    r"project / union $=$ $\Delta_F$, $\Sigma_F$, $\Pi_F$",
    "equality of key values, cardinality,",
    r"$\mathrm{NULL}$ semantics, referential integrity",
])
panel(0.53, 0.30, 0.465, 0.60, "continuous layer  (numbers, directions)", ORANGE, [
    r"column $=$ generator $e_j$, row $=$ $\sum_j x_{ij}e_j$",
    "covariance spectrum, effective rank",
    "ridge / truncated fit, rotor inference",
    "anomaly score, phase passport",
    "rotor schedule for an MZI mesh",
])
ax.text(0.50, 0.60, "shared\nschema", ha="center", va="center", fontsize=8.2,
        color=GRAY, linespacing=1.2,
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=GRAY, lw=0.7))

ax.add_patch(FancyBboxPatch((0.005, 0.055), 0.99, 0.185,
                            boxstyle="round,pad=0.006,rounding_size=0.014",
                            facecolor=GRAY, alpha=0.06, edgecolor=GRAY, lw=1.0))
ax.text(0.5, 0.205, "the boundary, stated as a finding", ha="center", fontsize=8.6,
        color=GRAY)
ax.text(0.5, 0.155,
        "Deferred: index-free key matching. Open to geometry: approximate joins and "
        "entity resolution,\njoin-cardinality estimation, missing-value completion "
        "— all numeric problems inside the relational stack.",
        ha="center", va="top", fontsize=7.9, linespacing=1.3)
ax.set_xlim(0, 1); ax.set_ylim(0, 0.92); ax.axis("off")
fig.tight_layout()
fig.savefig("figs/fig2_layers.pdf", bbox_inches="tight")
plt.close(fig)
print("fig2_layers.pdf written.")


# ---------------------------------------------------------------------------
# Figure 4: the bivector energy, measured
# ---------------------------------------------------------------------------
fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.0, 2.75))

naives, closeds = [], []
rng3 = np.random.default_rng(23)
for _ in range(160):
    n = int(rng3.integers(3, 14))
    d = int(rng3.integers(2, 9))
    X = rng3.normal(size=(n, d)) * rng3.uniform(0.3, 3.0)
    naives.append(total_bivector_energy(X))
    closeds.append(closed_form_energy(X))
naives, closeds = np.array(naives), np.array(closeds)
lim = [min(naives.min(), closeds.min()) * 0.5, max(naives.max(), closeds.max()) * 2]
axa.plot(lim, lim, color=LIGHT, lw=1.0, zorder=1)
axa.scatter(naives, closeds, s=11, color=BLUE, alpha=0.8, zorder=3)
axa.set_xscale("log"); axa.set_yscale("log")
axa.set_xlim(*lim); axa.set_ylim(*lim)
axa.set_xlabel(r"pairwise sum, $O(n^2d^2)$", fontsize=8.4)
axa.set_ylabel(r"closed form, $O(nd^2)$", fontsize=8.4)
axa.tick_params(labelsize=7.4)
rel = np.abs(naives - closeds) / np.maximum(np.abs(naives), 1e-300)
axa.text(0.05, 0.93, f"max relative\ndeviation {rel.max():.1e}",
         transform=axa.transAxes, fontsize=7.6, va="top", color=GRAY,
         linespacing=1.25)
for s in ("top", "right"):
    axa.spines[s].set_visible(False)
axa.set_title("(a) the identity, 160 random tables", fontsize=9.3, pad=3)

ranks = np.arange(1, 9)
measured = []
for r in ranks:
    d, n = 8, 60
    B = np.linalg.qr(rng3.normal(size=(d, d)))[0][:, :r]
    X = rng3.normal(size=(n, r)) @ B.T
    lam = np.linalg.eigvalsh(X.T @ X)
    measured.append(2 * closed_form_energy(X) / lam.sum() ** 2)
rr = np.linspace(1, 8, 200)
axb.plot(rr, 1 - 1 / rr, color=LIGHT, lw=1.4, zorder=1, label=r"$1-1/r$")
axb.scatter(ranks, measured, s=22, color=ORANGE, zorder=3,
            label="measured tables")
axb.set_xlabel("exact rank of the table", fontsize=8.4)
axb.set_ylabel(r"$2E_\wedge / (\mathrm{tr}\,G)^2$", fontsize=8.4)
axb.set_ylim(-0.06, 1.0)
axb.tick_params(labelsize=7.4)
axb.grid(color=LIGHT, lw=0.5, zorder=0)
axb.legend(fontsize=7.4, frameon=False, loc="lower right")
for s in ("top", "right"):
    axb.spines[s].set_visible(False)
axb.set_title("(b) what it measures: effective rank", fontsize=9.3, pad=3)

fig.tight_layout()
fig.savefig("figs/fig2_bivector.pdf", bbox_inches="tight")
plt.close(fig)
print("fig2_bivector.pdf written.")


# ---------------------------------------------------------------------------
# Figure 5: coupling across heterogeneous dimensions (subspace-JADE)
# ---------------------------------------------------------------------------
fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.0, 3.05),
                               gridspec_kw={"width_ratios": [1.12, 1.0]})

# (a) which global axis pairs any single matrix jointly observes
A1, A2 = [0, 1, 2], [1, 2, 3, 4]
D = 5
p1 = {(i, j) for i in A1 for j in A1 if i < j}
p2 = {(i, j) for i in A2 for j in A2 if i < j}
for i in range(D):
    for j in range(i + 1, D):
        in1, in2 = (i, j) in p1, (i, j) in p2
        if in1 and in2:
            fc, ec, alpha, txt = GRAY, GRAY, 0.42, "s"
        elif in1:
            fc, ec, alpha, txt = BLUE, BLUE, 0.22, ""
        elif in2:
            fc, ec, alpha, txt = ORANGE, ORANGE, 0.22, ""
        else:
            fc, ec, alpha, txt = "white", "#bbbbbb", 1.0, "x"
        axa.add_patch(Rectangle((j - 0.5, -i - 0.5), 1, 1, facecolor=fc,
                                alpha=alpha, edgecolor=ec, lw=0.8))
        if txt == "x":
            axa.plot([j - 0.26, j + 0.26], [-i - 0.26, -i + 0.26],
                     color="#999999", lw=1.0)
            axa.plot([j - 0.26, j + 0.26], [-i + 0.26, -i - 0.26],
                     color="#999999", lw=1.0)
        if txt == "s":
            axa.text(j, -i, "shared", ha="center", va="center", fontsize=6.6,
                     color="#333333")
for k in range(1, D):
    axa.text(k, 0.72, str(k), ha="center", va="center", fontsize=8.0,
             color="#444444")
for k in range(D - 1):
    axa.text(-1.05, -k, str(k), ha="center", va="center", fontsize=8.0,
             color="#444444")
axa.text(2.0, 1.30, "global axis pairs", ha="center", fontsize=8.6, color="#444444")
handles = [
    (BLUE, 0.22, r"only $M_1$ on $\{0,1,2\}$"),
    (ORANGE, 0.22, r"only $M_2$ on $\{1,2,3,4\}$"),
    (GRAY, 0.42, "both: one shared angle"),
    ("white", 1.0, "no matrix observes both"),
]
for k, (c, al, lab) in enumerate(handles):
    y = -4.55 - 0.52 * k
    axa.add_patch(Rectangle((-1.35, y - 0.2), 0.4, 0.4, facecolor=c, alpha=al,
                            edgecolor=GRAY if c == "white" else c, lw=0.8))
    axa.text(-0.80, y, lab, ha="left", va="center", fontsize=7.4)
axa.set_xlim(-1.5, 4.8); axa.set_ylim(-6.8, 1.6)
axa.set_aspect("equal"); axa.axis("off")
axa.set_title("(a) only jointly observed pairs may rotate", fontsize=9.3, pad=2)

# (b) the measured weighting trade-off
labels = ["small matrix\n" + r"$\|M\|_F$ small", "large matrix\n" + r"$\sim\!1000\times$ larger"]
initial = [1.96, 1.37e6]
unw = [0.380, 2.0e-7]
wtd = [0.0858, 1.94e5]
x = np.arange(2)
w = 0.26
for k, (vals, col, lab) in enumerate([(initial, LIGHT, "initial"),
                                      (unw, BLUE, "unweighted"),
                                      (wtd, ORANGE, r"$1/\|M_k\|_F^2$")]):
    axb.bar(x + (k - 1) * w, vals, width=w * 0.9, color=col, zorder=3,
            label=lab, edgecolor="none")
axb.set_yscale("log")
axb.set_ylim(1e-8, 1e8)
axb.set_xticks(x); axb.set_xticklabels(labels, fontsize=7.8)
axb.set_ylabel("own off-diagonal residual", fontsize=8.4)
axb.tick_params(axis="y", labelsize=7.4)
axb.grid(axis="y", color=LIGHT, lw=0.5, zorder=0)
axb.legend(fontsize=7.2, frameon=False, loc="upper left", ncol=1)
for s in ("top", "right"):
    axb.spines[s].set_visible(False)
axb.set_title("(b) weighting is a trade-off, not a free lunch", fontsize=9.3, pad=2)

fig.tight_layout()
fig.savefig("figs/fig2_subspace.pdf", bbox_inches="tight")
plt.close(fig)
print("fig2_subspace.pdf written.")
