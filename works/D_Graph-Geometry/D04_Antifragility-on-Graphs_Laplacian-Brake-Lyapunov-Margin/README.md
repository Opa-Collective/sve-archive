# D04 · Antifragility on Graphs: The Laplacian Brake, the Lyapunov Margin, and Multilayer Supra-Laplacian Coupling as One Form (Practitioner's Notes #4–5)

> Curvature gain, Laplacian brake and Lyapunov margin shown to be one quadratic form; multilayer supra-Laplacian coupling.

| | |
|---|---|
| Track | D · Graph Geometry, Systemic Risk & Antifragility (measured, with code) |
| Original DOI, latest version | [10.5281/zenodo.21620291](https://doi.org/10.5281/zenodo.21620291) (v4.0, 2026-07-27) |
| Concept DOI, all versions | [10.5281/zenodo.21620290](https://doi.org/10.5281/zenodo.21620290) |
| First published on Zenodo | 2026-07-27 |
| Zenodo usage on 2026-12-18 | 62 views · 158 downloads |
| Keywords | graph rewiring; Ollivier–Ricci curvature; Dirichlet energy; Laplacian regularisation; Lyapunov stability; input-to-state stability; algebraic connectivity; Ghosh–Boyd; graph signal processing; over-squashing; fractional programming; network resilience; self-healing networks; multilayer networks; multiplex; supra-Laplacian; graph bottlenecks; coupled quasi-harmonic bases; joint diagonalization; Braess paradox; interdependent networks; grounded Laplacian; Kuramoto synchronization; switched systems; contagion; mixed-integer programming; multi-commodity flow; systemic risk; multimodal transport |

## Files

- `D04_Antifragility-on-Graphs_Laplacian-Brake-Lyapunov-Margin_v4.0.pdf`
- `supplementary/D04_antifragility_multilayer.pdf`
- `supplementary/antifragility_multilayer.tex`
- `supplementary/antifragility_three_terms.tex`
- `supplementary/exp21_multilayer.py`
- `supplementary/exp22_single.py`
- `supplementary/lyap1.py`
- `supplementary/mlx.py`
- `supplementary/results_antifragility_multilayer.json`
- `supplementary/results_antifragility_three_terms.json`

`zenodo-original/` holds the original Zenodo description and full metadata of every version, unchanged.

## Versions

| Version | Published | DOI |
|---|---|---|
| v4.0 | 2026-07-27 | [10.5281/zenodo.21620291](https://doi.org/10.5281/zenodo.21620291) |

## Related works in this archive

- **D01** Measurable Social Geometry
- **D02** Antifragility on Graphs: The Bottleneck Hierarchy, the Inverse Problem, and an Honest KPI — Measured. Practiti
- **D03** The Pipeline at Work: Spectral Pre-Screening, Sinkhorn, Incremental Updates, and In-Library GNN Rewiring — the
- **D05** Systemic Geometry Under Stress: From Measurable Social Geometry and Bottleneck Cascades to Controlled Diffusio

## Original Zenodo description (latest version, verbatim text)

antifragility_three_terms.pdf

This note tests a three-term objective for graph fortification: maximise the Ollivier–Ricci curvature gain, subtract a Laplacian/Dirichlet brake that protects the node signal, and add a Lyapunov margin that guarantees shocks decay. Written out, two of the three terms turn out to be the same quadratic form with opposite signs, evaluated on different vectors — and a fourth classical selector, Ghosh–Boyd, is that same form again.

For a candidate edge (u,v) added with weight δ, the change in the brake is exactly δ‖x_u − x_v‖², the change in the Lyapunov dissipation rate at a shock w is exactly δ(w_u − w_v)², the Ghosh–Boyd score is δ(f_u − f_v)², and the first-order ISS response is governed by ((L⁺w)_u − (L⁺w)_v). Every selector in the family is the squared difference of some node potential across the candidate edge; curvature is the only ingredient that is not. The identities are verified numerically to 1.6e-10.

Measured consequences, on two planted single-graph families with a signal on the nodes (blocks: V=200, E≈820; interbank core–periphery: V=400, E≈730; three seeds):

- 
The instruments are not independent — ISS and Ghosh–Boyd correlate at exactly 1.00, dissipation with Ghosh–Boyd at 0.86, and the two selectors return bit-identical graphs in 3/3 seeds, while curvature correlates with the family at only 0.08–0.16: two and a half instruments, not four.

- 
In a 3×3 weight grid, the Lyapunov term changes the selected edge in one cell out of twenty-seven — as a third term on a single graph, it is inert.

- 
The brake does bind and is expensive: at weight 2 it gives up 16–97% of the curvature gain for a Dirichlet-energy improvement of 0.1–0.3 percentage points and a downstream accuracy change within classifier noise.

- 
The brake and the Lyapunov term cancel exactly to the extent that what one wants to preserve lies along what one wants to dissipate (rank correlation −0.86); at realistic feature noise the raw brake measures noise rather than structure (−0.06), but low-passing the features first restores it to −0.65…−0.86.

- 
The ratio selector the algebra implies — dissipation per unit signal damage, (w_u−w_v)²/‖x_u−x_v‖² — needs no tuning, no LP, no eigensolve, runs in under 0.1 s against the exact greedy's 7 s, and buys 93–99% of Ghosh–Boyd's λ₂ at a third of the signal damage.

- 
The spectral pre-screen fails the selection task again: the exact optimum ranked 85–101 of 200 in 3/3 seeds, while similarity and ratio screens ranked it 3–44 — replicating on a single graph the negative result Note #4 found on a multiplex.

- 
In a closed repair loop (8 rounds × −3/+2 edges), curvature-greedy repair cost 2.1 and 1.2 accuracy points below doing nothing at all — no repair policy beat leaving the graph alone.

Reconciliation with Note #3, where a signal brake demonstrably protected accuracy: the brake's value scales with the volume of rewiring, not with the presence of a signal — inert at K=3, material at K=16, decisive at thousands of edges.

Constructive proposal: stop scalarising and treat the problem as a generalised Rayleigh quotient over a partitioned set of directions (preserve the signal subspace, dissipate the shock subspace), solvable as a linear-fractional program.

Limitations: two synthetic families, no real data, a smoothing + nearest-centroid downstream proxy rather than a GNN, small budgets, undirected and unweighted edges, no LMI/SDP, and only a single shock direction at a time.

antifragility_multilayer.pdf

Note #3 of this series closed by naming multilayer structure "the honest gap". This experimental addendum walks into the gap: it extends the curvature-based bottleneck cascade to a multiplex, and reports what the instruments read on a planted two-layer family (two layers × 100 nodes, ~600 arcs, 20 interchange arcs, three seeds). The results mostly contradict the hopeful version of the multilayer story, and the way they fail is the contribution.

Measured.

- 
Coupling creates a bottleneck species that no single-layer analysis contains: the interchange itself takes 15–17 of the 20 worst-curvature slots and 4–5 of the first 6 unpeeling removals.

- 
The second layer donates survivability, not geometry — the isolated layer splits when its bridge fails (LCC 0.50) while the multiplex keeps a detour of 7–9, yet the corridor's curvature is bit-identical to its single-layer value, and worse once a transfer sits at its endpoints.

- 
Cross-layer budget substitution — the headline idea — buys exactly zero: at K = 4, spending in the neighbouring layer or on new transfers moved the watched curvature by 0.000 in 3/3 seeds, while the same budget at home bought +0.267 to +0.329 per edge; a two-line support-locality proposition predicts this in advance, and the measured substitution elasticity, where it exists at all, is 0–0.45 (median ≈0.21).

- 
Cross-layer Braess is one-directional: intra-layer additions damaged zero arcs in the other layer; transfer additions damaged 18–24 arcs in one layer and 12–25 in the other while buying nothing.

- 
The interdependent geometric cascade is not observed — killing a layer's only bridge changed the curvature of 0 of 272–321 arcs in the other layer; what is interdependent is connectivity.

- 
The supra-Fiedler screen has a validity regime: recall of planted bridges is 6/6 while the interlayer cut outweighs the intra-layer cut, and collapses to 0/6 once it does not, the Fiedler mode flipping to the interlayer mode; a one-dot-product diagnostic detects the flip.

- 
Coupled quasi-harmonic bases (Procrustes alignment on 20 anchors) transfer correspondence at 0.87 correlation to 80 held-out nodes and are immune to the coupling parameter — but the naive per-layer eigenvector scores 1.00 on this family, so the machinery only pays where node sets genuinely differ.

- 
The spectral pre-screen that works for detection fails for selection: the exact pool optimum sat at spectral rank 85–120 of 266 in 3/3 seeds.

- 
On the Lyapunov question: for linear consensus the contraction factor is λ₂ in disguise, but under nonlinear Kuramoto the ranking of selectors depends on where the shock lands — curvature-greedy repair resynchronises 12–21% faster against a kick across the corridor it repaired and 38–65% slower against a kick in the other layer. That asymmetry, not the LMI machinery, is the argument for an input-to-state formulation.

The MILP / multi-commodity-flow formulation of the multilayer inverse problem is stated exactly; no MILP or LMI solver was run.

Also raised and left open: the self-healing repair loop is a switched system, so per-round certificates do not compose; directed (non-normal) layers can amplify shocks transiently while every eigenvalue reports stability; and raising λ₂ lowers the delay margin π/(2λ_max) (measured cost here: 0–7.7%).

The record includes the full experiment suite (mlx.py, exp21_multilayer.py) and raw results (results.json); every number in the note comes from that code.

Limitations: one synthetic family, two layers, undirected, V = 200, no real data.
