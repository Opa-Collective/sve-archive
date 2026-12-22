# D02 · Antifragility on Graphs: The Bottleneck Hierarchy, the Inverse Problem, and an Honest KPI — Measured. Practitioner's Note with a Reference Implementation (graph-bottlenecks v0.4.0)

> From bottleneck detection to action: unpeeling hierarchy, inverse fortification, Braess effects and an honest antifragility KPI.

| | |
|---|---|
| Track | D · Graph Geometry, Systemic Risk & Antifragility (measured, with code) |
| Original DOI, latest version | [10.5281/zenodo.21607661](https://doi.org/10.5281/zenodo.21607661) (v2.0, 2026-07-26) |
| Concept DOI, all versions | [10.5281/zenodo.21604956](https://doi.org/10.5281/zenodo.21604956) |
| First published on Zenodo | 2026-07-26 |
| Zenodo usage on 2026-12-18 | 88 views · 66 downloads |
| Keywords | graph theory; Ollivier-Ricci curvature; network bottlenecks; antifragility; robustness; network fortification; systemic risk; interbank networks; graph rewiring; over-squashing; graph neural networks; Braess paradox; spectral gap; reproducible research; swarm intelligence; ant colony optimization; Physarum polycephalum; self-healing networks; directed graphs |

## Files

- `D02_Antifragility-on-Graphs_Bottleneck-Hierarchy_v2.0.pdf`
- `earlier-versions/v1.0_21604957/D02_v1.0_antifragility_on_graphs.pdf`
- `earlier-versions/v1.0_21604957/antifragility_on_graphs.tex`
- `earlier-versions/v1.0_21604957/graph-bottlenecks-v0.3.zip`
- `supplementary/D02_pipeline_at_work.pdf`
- `supplementary/antifragility_on_graphs.tex`
- `supplementary/graph-bottlenecks-v0.4.zip`

`zenodo-original/` holds the original Zenodo description and full metadata of every version, unchanged.

## Versions

| Version | Published | DOI |
|---|---|---|
| v1.0 | 2026-07-26 | [10.5281/zenodo.21604957](https://doi.org/10.5281/zenodo.21604957) |
| v2.0 | 2026-07-26 | [10.5281/zenodo.21607661](https://doi.org/10.5281/zenodo.21607661) |

## Related works in this archive

- **D01** Measurable Social Geometry
- **D03** The Pipeline at Work: Spectral Pre-Screening, Sinkhorn, Incremental Updates, and In-Library GNN Rewiring — the
- **D04** Antifragility on Graphs: The Laplacian Brake, the Lyapunov Margin, and Multilayer Supra-Laplacian Coupling as 
- **D05** Systemic Geometry Under Stress: From Measurable Social Geometry and Bottleneck Cascades to Controlled Diffusio

## Original Zenodo description (latest version, verbatim text)

A measured practitioner's note extending the curvature-based bottleneck detection cascade to action: the K-step unpeeling hierarchy, the inverse fortification problem (curvature-greedy vs Ghosh–Boyd vs random; geometric Braess effects measured everywhere), liquidity reweighting, adversarial attack/defence on the same instrument, signal-aware rewiring on Cora (do no harm, no gain), the buffer-node/CCP pattern, and an antifragility KPI that honestly fails Taleb's convexity test on static graphs. Version 0.4 sends five probes further out, each measured: (1) a Braess guard — harmless additions do not exist (17/18 admission attempts fail); the neighbourhood audit works as a tie-breaker: same watched gains, softer worst drop (interbank −0.308 → −0.038) at 2.6–29× the cost; (2) an ant-colony selector — loses to plain random on planted families; on the interbank graph recovers 2/3 of the greedy's gain at 0.6% of the cost — a shortlist generator, not a selector; (3) Physarum dynamics — the mould allocates 21% of the liquidity budget directly into the weak channels, autonomously rediscovering the central-bank mistake: efficiency, not resilience; (4) a self-healing closed loop — the experiment the Taleb finding asked for: every repairing policy ends geometrically stronger than it started under sustained shocks (measured antifragility at last), but the placebo passes too, and what local intelligence actually buys is zero stranded nodes, not superior geometry; (5) directed curvature — the worst corridor is 2× worse than its undirected shadow (−1.88 → −3.52) and the ranking reshuffles below rank 0. Two gate relaxations for signal-aware rewiring (global homophily budget; total-variation similarity as the degenerate Wasserstein limit) return the same null — the median floor was not the pivot. Every figure is produced by the published scripts (experiments/exp8–exp20); nothing is extrapolated. Timings are single-machine CPU (2 vCPU) wall-clock ±20%. Companion to "The Pipeline at Work".

Questions researched: 
Okay, we’ve identified a weak point. 
What do we do now? 
How do we allocate limited resources, and how do we verify that we’ve actually improved the system without making things worse elsewhere?
