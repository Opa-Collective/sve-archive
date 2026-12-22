"""Verify the Cl(2,0) phase-alignment identities used in the preprint,
then draw the two figures.

Figure 1: matrix as a bipartite multivector network + conflict-free rotor mesh.
Figure 2: the 2x2 microkernel as simultaneous phase alignment of two phasors.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Arc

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
# 1. Numeric verification of the identities stated in Section 2 of the paper
# ---------------------------------------------------------------------------
def R(t):
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s], [s, c]])

rng = np.random.default_rng(7)
for trial in range(2000):
    B = rng.normal(size=(2, 2)) * rng.uniform(0.1, 3.0)
    a, b, c, d = B[0, 0], B[0, 1], B[1, 0], B[1, 1]
    E, F, G, H = (a + d) / 2, (a - d) / 2, (b + c) / 2, (b - c) / 2
    cp = complex(E, H)          # even part  (scalar, bivector)
    cm = complex(F, G)          # odd  part  (vector components)
    # invariants
    assert abs(np.linalg.norm(B, "fro") ** 2 - 2 * (abs(cp) ** 2 + abs(cm) ** 2)) < 1e-10
    assert abs(np.linalg.det(B) - (abs(cp) ** 2 - abs(cm) ** 2)) < 1e-10
    # transformation law under B' = R(tl) B R(tr)^T
    tl, tr = rng.uniform(-np.pi, np.pi, size=2)
    Bp = R(tl) @ B @ R(tr).T
    ap, bp, cpp, dp = Bp[0, 0], Bp[0, 1], Bp[1, 0], Bp[1, 1]
    Ep, Fp, Gp, Hp = (ap + dp) / 2, (ap - dp) / 2, (bp + cpp) / 2, (bp - cpp) / 2
    assert abs(complex(Ep, Hp) - cp * np.exp(-1j * (tl - tr))) < 1e-10
    assert abs(complex(Fp, Gp) - cm * np.exp(+1j * (tl + tr))) < 1e-10
    # closed-form phase-locking angles (as in lie_svd_micro.rs)
    sum_angle = np.arctan2(-(b + c), a - d)      # = -arg(cm)
    diff_angle = np.arctan2(b - c, a + d)        # = +arg(cp)
    thl = 0.5 * (sum_angle + diff_angle)
    thr = 0.5 * (sum_angle - diff_angle)
    Bd = R(thl) @ B @ R(thr).T
    assert abs(Bd[0, 1]) < 1e-10 and abs(Bd[1, 0]) < 1e-10
    s1, s2 = abs(cp) + abs(cm), abs(abs(cp) - abs(cm))
    got = sorted(np.abs(np.diag(Bd)), reverse=True)
    assert abs(got[0] - s1) < 1e-10 and abs(got[1] - s2) < 1e-10
    # cross-check against numpy SVD
    sv = np.linalg.svd(B, compute_uv=False)
    assert abs(sv[0] - s1) < 1e-9 and abs(sv[1] - s2) < 1e-9
print("All Cl(2,0) phase-alignment identities verified on 2000 random 2x2 blocks.")

# ---------------------------------------------------------------------------
# Round-robin conflict-free layers (mirrors layer_pairs in lie_svd_joint.rs)
# ---------------------------------------------------------------------------
def layer_pairs(n, layer):
    m = n if n % 2 == 0 else n + 1
    ring = m - 1
    out = []
    for k in range(m // 2):
        if k == 0:
            a, b = m - 1, layer % ring
        else:
            a, b = (layer + k) % ring, (layer + ring - k) % ring
        if a < n and b < n:
            out.append((min(a, b), max(a, b)))
    return out

# ---------------------------------------------------------------------------
# Figure 1: multivector network (a) + conflict-free rotor mesh (b)
# ---------------------------------------------------------------------------
n = 6
A = np.full((n, n), 0.10)
for i in range(n):
    for j in range(n):
        if i // 3 == j // 3:
            A[i, j] = 1.6
A += 0.18 * np.sin(np.add.outer(np.arange(n) * 1.7, np.arange(n) * 2.3))
A = np.abs(A)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.9),
                               gridspec_kw={"width_ratios": [1.0, 1.25]})

# (a) bipartite network
ys = np.linspace(1, 0, n)
amax = A.max()
for i in range(n):
    for j in range(n):
        w = A[i, j] / amax
        ax1.plot([0.06, 0.94], [ys[i], ys[j]], color=GRAY,
                 lw=0.35 + 2.4 * w**2, alpha=0.12 + 0.75 * w**2,
                 solid_capstyle="round", zorder=1)
for i in range(n):
    ax1.add_patch(Circle((0.0, ys[i]), 0.052, color=BLUE, zorder=3))
    ax1.text(-0.13, ys[i], rf"$e_{{{i+1}}}$", ha="right", va="center",
             fontsize=10, color=BLUE)
    ax1.add_patch(Circle((1.0, ys[i]), 0.052, color=ORANGE, zorder=3))
    ax1.text(1.13, ys[i], rf"$f_{{{i+1}}}$", ha="left", va="center",
             fontsize=10, color=ORANGE)
ax1.text(0.5, 1.22, r"$A=\sum_{ij} a_{ij}\, e_i \otimes f_j$",
         ha="center", va="center", fontsize=11)
ax1.text(0.0, -0.18, "row\ngenerators", ha="center", va="top",
         fontsize=8, color=BLUE)
ax1.text(1.0, -0.18, "column\ngenerators", ha="center", va="top",
         fontsize=8, color=ORANGE)
ax1.set_xlim(-0.32, 1.32); ax1.set_ylim(-0.42, 1.34)
ax1.set_aspect("equal"); ax1.axis("off")
ax1.set_title("(a) operator as a coupling network", fontsize=9.5, pad=6)

# (b) conflict-free rotor mesh
layers = n - 1
wy = np.linspace(1, 0, n)
x0, x1 = 0.0, 1.0
xs = np.linspace(0.14, 0.9, layers)
for i in range(n):
    ax2.plot([x0, x1], [wy[i], wy[i]], color="#9a9a9a", lw=0.9, zorder=1)
    ax2.text(x0 - 0.045, wy[i], rf"$e_{{{i+1}}},f_{{{i+1}}}$",
             ha="right", va="center", fontsize=8.2, color="#444444")
for L in range(layers):
    for (i, j) in layer_pairs(n, L):
        ax2.plot([xs[L], xs[L]], [wy[i], wy[j]], color=BLUE, lw=1.5, zorder=2)
        ym = 0.5 * (wy[i] + wy[j])
        ax2.add_patch(Circle((xs[L], ym), 0.026, facecolor="white",
                             edgecolor=BLUE, lw=1.4, zorder=3))
        ax2.plot([xs[L]], [wy[i]], marker="o", ms=3.2, color=BLUE, zorder=3)
        ax2.plot([xs[L]], [wy[j]], marker="o", ms=3.2, color=BLUE, zorder=3)
ax2.annotate(r"$(\theta_L,\theta_R)$ rotor cell",
             xy=(xs[0], 0.5 * (wy[0] + wy[4])), xytext=(0.30, 1.24),
             fontsize=8.5, color=BLUE,
             arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.7))
for L in range(layers):
    ax2.text(xs[L], -0.13, rf"$\ell_{{{L+1}}}$", ha="center", va="top",
             fontsize=8.2, color="#444444")
ax2.set_xlim(-0.24, 1.05); ax2.set_ylim(-0.30, 1.34)
ax2.set_aspect("equal"); ax2.axis("off")
ax2.set_title("(b) one sweep = $n-1$ conflict-free rotor layers",
              fontsize=9.5, pad=6)

fig.tight_layout()
fig.savefig("figs/fig_network.pdf", bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------------------
# Figure 2: phase alignment of the two Clifford phasors
# ---------------------------------------------------------------------------
def phasor_panel(ax, modulus, angle_deg, label, rot_label, re_lab, im_lab, col):
    th = np.deg2rad(angle_deg)
    lim = 1.25
    ax.axhline(0, color=LIGHT, lw=0.9, zorder=0)
    ax.axvline(0, color=LIGHT, lw=0.9, zorder=0)
    circ = Circle((0, 0), modulus, fill=False, color=LIGHT, ls=":", lw=1.0)
    ax.add_patch(circ)
    # initial phasor
    ax.add_patch(FancyArrowPatch((0, 0), (modulus * np.cos(th), modulus * np.sin(th)),
                                 arrowstyle="-|>", mutation_scale=13,
                                 color=col, lw=1.9, zorder=3))
    ax.text(modulus * np.cos(th) * 1.16, modulus * np.sin(th) * 1.16, label,
            ha="center", va="center", fontsize=12, color=col)
    # aligned phasor on the positive real axis
    ax.add_patch(FancyArrowPatch((0, 0), (modulus, 0),
                                 arrowstyle="-|>", mutation_scale=13,
                                 color="#3d3d3d", lw=1.9, zorder=3))
    # rotation arc
    arc = Arc((0, 0), 1.5 * modulus, 1.5 * modulus, angle=0,
              theta1=6, theta2=angle_deg - 6, color=GRAY, lw=1.1, ls="--")
    ax.add_patch(arc)
    mid = np.deg2rad(0.45 * angle_deg)
    ax.add_patch(FancyArrowPatch(
        (0.75 * modulus * np.cos(np.deg2rad(14)), 0.75 * modulus * np.sin(np.deg2rad(14))),
        (0.75 * modulus * np.cos(np.deg2rad(7)), 0.75 * modulus * np.sin(np.deg2rad(7))),
        arrowstyle="-|>", mutation_scale=10, color=GRAY, lw=1.1, zorder=2))
    ax.text(0.93 * modulus * np.cos(mid), 0.93 * modulus * np.sin(mid) + 0.06,
            rot_label, fontsize=10, color="#3d3d3d", ha="left", va="bottom")
    ax.text(lim, -0.09, re_lab, ha="right", va="top", fontsize=9)
    ax.text(0.05, lim - 0.03, im_lab, ha="left", va="top", fontsize=9)
    ax.set_xlim(-lim, lim); ax.set_ylim(-0.55, lim)
    ax.set_aspect("equal"); ax.axis("off")

fig, (axl, axr) = plt.subplots(1, 2, figsize=(7.0, 2.75))
phasor_panel(axl, 1.0, 55, r"$c_+ = E + \mathrm{i}H$",
             r"$e^{-\mathrm{i}(\theta_L-\theta_R)}$",
             r"$E$ (scalar)", r"$H$ (torsion)", BLUE)
axl.set_title(r"(a) even phasor: $\rho_+=|c_+|$ invariant", fontsize=9.5, pad=4)
phasor_panel(axr, 0.62, 118, r"$c_- = F + \mathrm{i}G$",
             r"$e^{+\mathrm{i}(\theta_L+\theta_R)}$",
             r"$F$ (gap)", r"$G$ (strain)", ORANGE)
axr.set_title(r"(b) odd phasor: $\rho_-=|c_-|$ invariant", fontsize=9.5, pad=4)
fig.text(0.5, 0.015,
         r"$\sigma_1=\rho_++\rho_-\,,\qquad \sigma_2=|\rho_+-\rho_-|$",
         ha="center", va="bottom", fontsize=11)
fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.savefig("figs/fig_phase_alignment.pdf", bbox_inches="tight")
plt.close(fig)

print("Figures written to figs/.")

# ---------------------------------------------------------------------------
# 3. Numeric verification of the so(4) self-dual / anti-self-dual split
#    (mirrors analyze_block4_signature in lie_svd_block4.rs)
# ---------------------------------------------------------------------------
def skew_from_components(w):
    """w = (w12, w13, w14, w23, w24, w34) -> 4x4 skew matrix W_ab = w_ab."""
    w12, w13, w14, w23, w24, w34 = w
    W = np.zeros((4, 4))
    W[0, 1], W[0, 2], W[0, 3] = w12, w13, w14
    W[1, 2], W[1, 3], W[2, 3] = w23, w24, w34
    return W - W.T

def hodge_star(W):
    """(*W)_ab = 1/2 eps_abcd W_cd on R^4 with the standard orientation."""
    eps = np.zeros((4, 4, 4, 4))
    from itertools import permutations
    for p in permutations(range(4)):
        sign = 1
        q = list(p)
        for i in range(4):
            for j in range(i + 1, 4):
                if q[i] > q[j]:
                    sign = -sign
        eps[p] = sign
    return 0.5 * np.einsum("abcd,cd->ab", eps, W)

rng = np.random.default_rng(11)
for trial in range(2000):
    w = rng.normal(size=6)
    w12, w13, w14, w23, w24, w34 = w
    r2 = np.sqrt(0.5)
    sd = np.array([(w12 + w34), (w13 - w24), (w14 + w23)]) * r2
    asd = np.array([(w12 - w34), (w13 + w24), (w14 - w23)]) * r2
    # the split is orthogonal and norm-preserving
    assert abs(sd @ sd + asd @ asd - w @ w) < 1e-10
    # self-dual triple builds a +1 eigenvector of the Hodge star, anti-self-dual a -1
    Wsd = skew_from_components([sd[0] * r2, sd[1] * r2, sd[2] * r2,
                                sd[2] * r2, -sd[1] * r2, sd[0] * r2])
    Wasd = skew_from_components([asd[0] * r2, asd[1] * r2, asd[2] * r2,
                                 -asd[2] * r2, asd[1] * r2, -asd[0] * r2])
    assert np.abs(hodge_star(Wsd) - Wsd).max() < 1e-10
    assert np.abs(hodge_star(Wasd) + Wasd).max() < 1e-10
    # the two halves commute: so(4) = su(2) (+) su(2)
    assert np.abs(Wsd @ Wasd - Wasd @ Wsd).max() < 1e-10
print("so(4) self-dual / anti-self-dual split verified on 2000 random 4x4 skew blocks.")

# ---------------------------------------------------------------------------
# Figure 3: the 4x4 cell -- Hodge splitting of the bivector plane (a)
#           and the butterfly quartet schedule (b)
# ---------------------------------------------------------------------------
from matplotlib.patches import FancyBboxPatch, Polygon

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.95),
                               gridspec_kw={"width_ratios": [1.0, 1.05]})

# (a) six bivectors, paired by the Hodge star, split into two triangles
labels = [r"$e_{12}$", r"$e_{34}$", r"$e_{13}$", r"$e_{24}$",
          r"$e_{14}$", r"$e_{23}$"]
ang = np.deg2rad([90, 30, -30, -90, -150, 150])
order = [0, 2, 4, 1, 3, 5]          # place Hodge partners opposite each other
pos = {}
for slot, k in enumerate(order):
    pos[k] = np.array([np.cos(ang[slot]), np.sin(ang[slot])]) * 0.92
# Hodge pairing chords
for a, b in [(0, 1), (2, 3), (4, 5)]:
    ax1.plot([pos[a][0], pos[b][0]], [pos[a][1], pos[b][1]],
             color=LIGHT, lw=1.1, ls="--", zorder=1)
# the two triples
tri_sd = Polygon([pos[0], pos[2], pos[4]], closed=True, facecolor=BLUE,
                 alpha=0.10, edgecolor=BLUE, lw=1.4, zorder=2)
tri_asd = Polygon([pos[1], pos[3], pos[5]], closed=True, facecolor=ORANGE,
                  alpha=0.10, edgecolor=ORANGE, lw=1.4, ls=(0, (4, 2)), zorder=2)
ax1.add_patch(tri_sd)
ax1.add_patch(tri_asd)
for k in range(6):
    col = BLUE if k in (0, 2, 4) else ORANGE
    ax1.add_patch(Circle(pos[k], 0.085, facecolor="white", edgecolor=col,
                         lw=1.3, zorder=4))
    ax1.text(pos[k][0], pos[k][1], labels[k], ha="center", va="center",
             fontsize=8.5, color=col, zorder=5)
ax1.text(0.0, 1.36, r"$\Lambda^2\mathbb{R}^4 \;\cong\; \mathfrak{so}(4)$",
         ha="center", va="center", fontsize=10.5)
ax1.text(0.0, -1.34,
         r"$\mathfrak{su}(2)_+ \;\oplus\; \mathfrak{su}(2)_-$",
         ha="center", va="center", fontsize=10.5)
csd = (pos[0] + pos[2] + pos[4]) / 3.0
casd = (pos[1] + pos[3] + pos[5]) / 3.0
ax1.text(1.16, 0.86, "self-dual", fontsize=8.3, color=BLUE,
         ha="center", va="center")
ax1.text(-1.16, -0.86, "anti-self-dual", fontsize=8.3,
         color=ORANGE, ha="center", va="center")
ax1.plot([csd[0] + 0.16, 1.02], [csd[1] + 0.10, 0.78], color=BLUE,
         lw=0.6, alpha=0.55)
ax1.plot([casd[0] - 0.16, -1.02], [casd[1] - 0.10, -0.78], color=ORANGE,
         lw=0.6, alpha=0.55)
ax1.add_patch(Circle((0, 0), 0.115, facecolor="white", edgecolor=GRAY,
                     lw=0.8, zorder=5))
ax1.text(0, 0, r"$\star$", fontsize=10, color=GRAY, ha="center",
         va="center", zorder=6)
ax1.set_xlim(-1.60, 1.60); ax1.set_ylim(-1.50, 1.50)
ax1.set_aspect("equal"); ax1.axis("off")
ax1.set_title(r"(a) $4\times4$ torsion splits in two", fontsize=9.5, pad=2)

# (b) contiguous and butterfly quartet layers for n = 8
nb = 8
ys = np.linspace(1, 0, nb)
layers = [
    ("contiguous", [[0, 1, 2, 3], [4, 5, 6, 7]], BLUE),
    ("offset", [[2, 3, 4, 5]], BLUE),
    ("butterfly $s{=}2$", [[0, 2, 4, 6], [1, 3, 5, 7]], ORANGE),
]
xs = [0.16, 0.50, 0.84]
for i in range(nb):
    ax2.plot([0.02, 0.98], [ys[i], ys[i]], color="#c8c8c8", lw=0.8, zorder=1)
    ax2.text(-0.02, ys[i], str(i), ha="right", va="center", fontsize=7.6,
             color="#444444")
for (name, quartets, col), x in zip(layers, xs):
    for q in quartets:
        yy = [ys[a] for a in q]
        ax2.plot([x, x], [min(yy), max(yy)], color=col, lw=1.3, zorder=2)
        for a in q:
            ax2.plot([x], [ys[a]], marker="o", ms=4.0, color=col, zorder=3)
        ax2.add_patch(FancyBboxPatch(
            (x - 0.055, min(yy) - 0.045), 0.11, (max(yy) - min(yy)) + 0.09,
            boxstyle="round,pad=0.008,rounding_size=0.03",
            facecolor=col, alpha=0.09, edgecolor="none", zorder=1))
    ax2.text(x, -0.16, name, ha="center", va="top", fontsize=8.0, color=col)
ax2.set_xlim(-0.10, 1.02); ax2.set_ylim(-0.34, 1.20)
ax2.axis("off")
ax2.set_title(r"(b) quartet layers, $n=8$", fontsize=9.5, pad=2)

fig.tight_layout()
fig.savefig("figs/fig_so4.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_so4.pdf written.")

# ---------------------------------------------------------------------------
# Figure 4: Layer-0 golden phase dispersion (a) and the measured A/B (b)
# ---------------------------------------------------------------------------
GOLDEN_ANGLE = 2.39996322972865332
PHI = 1.6180339887498948

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75),
                               gridspec_kw={"width_ratios": [0.95, 1.3]})

# (a) golden vs commensurate phase lattice on 16 axes
K = 16
for r, mult, col, lab in [(1.0, 1.0, BLUE, r"rows: $k\,\theta_\varphi$"),
                          (0.62, PHI, ORANGE, r"cols: $k\,\varphi\,\theta_\varphi$")]:
    ax1.add_patch(Circle((0, 0), r, fill=False, color=LIGHT, lw=0.9))
    ph = (np.arange(K) * GOLDEN_ANGLE * mult) % (2 * np.pi)
    ax1.scatter(r * np.cos(ph), r * np.sin(ph), s=13, color=col, zorder=3)
    for k in range(K):
        ax1.plot([0, r * np.cos(ph[k])], [0, r * np.sin(ph[k])],
                 color=col, lw=0.45, alpha=0.35, zorder=2)
ax1.add_patch(Circle((0, 0), 1.42, fill=False, color=LIGHT, lw=0.9, ls=":"))
ph_u = np.arange(K) * 2 * np.pi / K
ax1.scatter(1.42 * np.cos(ph_u), 1.42 * np.sin(ph_u), s=11,
            facecolor="white", edgecolor=GRAY, lw=0.8, zorder=3)
ax1.text(0.0, 1.72, "commensurate lattice (resonant)", fontsize=7.6,
         color=GRAY, ha="center")
ax1.text(0.0, -1.80, r"rows $\theta_\varphi$" + "   " + r"columns $\varphi\theta_\varphi$",
         fontsize=8.0, ha="center", color="#444444")
ax1.set_xlim(-1.75, 1.75); ax1.set_ylim(-1.95, 1.95)
ax1.set_aspect("equal"); ax1.axis("off")
ax1.set_title("(a) Layer-0 phase sheet, $K=16$ axes", fontsize=9.5, pad=2)

# (b) measured A/B, N = 64, raw PhaseFlow off-diagonal (README 0.17/0.19 smokes)
profiles = ["uniform\nrandom", "degenerate\nspectrum", "jordan\ndefective"]
neither = [5.521e-2, 2.270e0, 4.815e-1]
prespin = [5.395e-2, 2.767e-11, 1.228e0]
jumps = [2.863e-12, 2.931e-11, 6.758e-1]
passes = [(152, 10, 10), (14, 24, 23), (152, 152, 152)]
x = np.arange(3)
w = 0.26
bars = [(neither, GRAY, "neither"),
        (prespin, BLUE, "Layer-0 pre-spin"),
        (jumps, ORANGE, "in-pass golden jumps")]
for k, (vals, col, lab) in enumerate(bars):
    ax2.bar(x + (k - 1) * w, vals, width=w * 0.9, color=col, alpha=0.85,
            label=lab, zorder=3)
    for i, v in enumerate(vals):
        ax2.text(x[i] + (k - 1) * w, v * 1.9, f"{passes[i][k]}", ha="center",
                 va="bottom", fontsize=6.6, color=col, rotation=0)
ax2.set_yscale("log")
ax2.set_ylim(3e-13, 5e3)
ax2.set_xticks(x); ax2.set_xticklabels(profiles, fontsize=8.0)
ax2.set_ylabel(r"raw $\|\mathrm{offdiag}\|_F$", fontsize=8.5)
ax2.tick_params(axis="y", labelsize=7.5)
ax2.grid(axis="y", color=LIGHT, lw=0.5, zorder=0)
ax2.legend(fontsize=7.0, frameon=False, ncol=1, loc="upper left")
for side in ("top", "right"):
    ax2.spines[side].set_visible(False)
ax2.set_title("(b) $N=64$: anti-resonance A/B (labels = passes)",
              fontsize=9.5, pad=2)

fig.tight_layout()
fig.savefig("figs/fig_golden.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_golden.pdf written.")

# ---------------------------------------------------------------------------
# Figure 5: one passport, several specialist routes, one hardware schedule
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.0, 3.5))

def box(x, y, w, h, text, col, fs=7.6, alpha=0.10, ls="solid", bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.004,rounding_size=0.012",
                                facecolor=col, alpha=alpha, edgecolor=col,
                                lw=1.0, linestyle=ls, zorder=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            color="#222222", zorder=3, linespacing=1.25,
            fontweight="bold" if bold else "normal")
    return (x, y, w, h)

def arrow(p, q, col=GRAY, lw=0.9, ls="-"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=8,
                                 color=col, lw=lw, linestyle=ls,
                                 shrinkA=0, shrinkB=0, zorder=1))

xin, win = 0.005, 0.175
inputs = [
    ("real  $A\\in\\mathbb{R}^{n\\times m}$", BLUE),
    ("complex  $A\\in\\mathbb{C}^{n\\times n}$", BLUE),
    ("family  $\\{M_k\\}$, $\\{A_k\\}$", BLUE),
    ("3-tensor  $\\mathcal{T}$", BLUE),
    ("channels $\\times$ samples", BLUE),
]
yin = np.linspace(0.80, 0.30, len(inputs))
in_boxes = [box(xin, y, win, 0.085, t, c) for (t, c), y in zip(inputs, yin)]
ax.text(xin + win / 2, 0.94, "inputs", fontsize=8.6, ha="center", color="#444444")

xp, wp = 0.225, 0.155
box(xp, 0.30, wp, 0.565,
    "\\texttt{PhasePassport}\n\n mean stress\nmax twist\ncausal disbalance\nentropy gap\nchirality\ngolden resonance"
    .replace("\\texttt{PhasePassport}", "PhasePassport"),
    GRAY, fs=7.4, alpha=0.07)
ax.text(xp + wp / 2, 0.94, "one cheap audit", fontsize=8.6, ha="center",
        color="#444444")
ax.text(xp + wp / 2, 0.255, r"$O(n^2)$, no Gram", fontsize=7.0, ha="center",
        color=GRAY)

xr, wr = 0.435, 0.235
routes = [
    ("Micro / Small / Block-4\n$2\\times2$, $4\\times4$, polar+Jacobi", ORANGE),
    ("PhaseFlow (+ golden Layer-0)\nreal phase locking", ORANGE),
    ("LieSvdComplex\nnative U(1) phases", ORANGE),
    ("Phase-JADE / Joint SVD\none basis for a family", ORANGE),
    ("Phase-BSS / HO-SVD\nsignals and tensors", ORANGE),
]
yr = np.linspace(0.795, 0.295, len(routes))
r_boxes = [box(xr, y, wr, 0.095, t, c) for (t, c), y in zip(routes, yr)]
ax.text(xr + wr / 2, 0.94, "specialist routes", fontsize=8.6, ha="center",
        color="#444444")

xo, wo = 0.735, 0.245
outs = [
    ("$U,\\ \\Sigma,\\ V^{\\mathsf{T}}$", BLUE),
    ("shared basis $V$ and $U$", BLUE),
    ("unmixing $W$, coherence", BLUE),
    ("Tucker core $\\mathcal{C}$, modes $U_m$", BLUE),
]
yo = np.linspace(0.775, 0.415, len(outs))
for (t, c), y in zip(outs, yo):
    box(xo, y, wo, 0.082, t, c)
ax.text(xo + wo / 2, 0.94, "numerical output", fontsize=8.6, ha="center",
        color="#444444")

# routing arrows
for (x, y, w, h) in in_boxes:
    arrow((x + w + 0.004, y + h / 2), (xp - 0.006, 0.58))
for (x, y, w, h) in r_boxes:
    arrow((xp + wp + 0.006, 0.58), (x - 0.004, y + h / 2))
    arrow((x + w + 0.004, y + h / 2), (xo - 0.006, 0.60), lw=0.7)

# hardware lane
box(xr, 0.075, wr + wo + 0.065, 0.13,
    "hardware schedule compiler\n"
    r"layer, channels $(i,j)$, $\phi_L,\phi_R,\theta$, source, kind  $\rightarrow$  JSON",
    ORANGE, fs=7.6, alpha=0.16)
arrow((xr + wr / 2, yr[4] - 0.006), (xr + wr / 2, 0.210), col=ORANGE, lw=1.1)
ax.text(xr + wr / 2 + 0.012, 0.250,
        "accepted rotor events (real and complex)", fontsize=6.9,
        color=ORANGE, ha="left", va="center")
ax.text(xr + (wr + wo + 0.065) / 2, 0.035,
        "MZI mesh  ·  FPGA rotor mesh", fontsize=7.4, ha="center", color=GRAY)

ax.set_xlim(-0.01, 1.005); ax.set_ylim(0.0, 1.0)
ax.axis("off")
fig.tight_layout()
fig.savefig("figs/fig_engine.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_engine.pdf written.")
