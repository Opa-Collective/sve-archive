# D03 · The Pipeline at Work: Spectral Pre-Screening, Sinkhorn, Incremental Updates, and In-Library GNN Rewiring — the Four Untested Items, Now Measured

> Spectral pre-screening, Sinkhorn, incremental updates and PyTorch-Geometric rewiring, measured; ships the graph-bottlenecks package.

| | |
|---|---|
| Track | D · Graph Geometry, Systemic Risk & Antifragility (measured, with code) |
| Original DOI, latest version | [10.5281/zenodo.21597762](https://doi.org/10.5281/zenodo.21597762) (v1.0, 2026-07-26) |
| Concept DOI, all versions | [10.5281/zenodo.21597761](https://doi.org/10.5281/zenodo.21597761) |
| First published on Zenodo | 2026-07-26 |
| Zenodo usage on 2026-12-18 | 54 views · 59 downloads |
| Keywords | Ollivier-Ricci curvature; graph bottleneck detection; optimal transport; Sinkhorn algorithm; spectral graph theory; Fiedler vector; graph neural networks; over-squashing; graph rewiring; incremental algorithms; systemic risk; interbank networks; network analysis; Python; PyTorch Geometric |

## Files

- `D03_Pipeline-at-Work_Graph-Bottleneck-Detection_v1.0.pdf`
- `supplementary/D03_antifragility_on_graphs.pdf`
- `supplementary/antifragility_on_graphs.tex`
- `supplementary/graph-bottlenecks-v0.2.zip`
- `supplementary/pipeline_at_work.tex`
- `supplementary/pipeline_at_work.zip`

`zenodo-original/` holds the original Zenodo description and full metadata of every version, unchanged.

## Versions

| Version | Published | DOI |
|---|---|---|
| v1.0 | 2026-07-26 | [10.5281/zenodo.21597762](https://doi.org/10.5281/zenodo.21597762) |

## Related works in this archive

- **D01** Measurable Social Geometry
- **D02** Antifragility on Graphs: The Bottleneck Hierarchy, the Inverse Problem, and an Honest KPI — Measured. Practiti
- **D04** Antifragility on Graphs: The Laplacian Brake, the Lyapunov Margin, and Multilayer Supra-Laplacian Coupling as 
- **D05** Systemic Geometry Under Stress: From Measurable Social Geometry and Bottleneck Cascades to Controlled Diffusio

## Original Zenodo description (latest version, verbatim text)

A practitioner's note, companion to the consolidated note on the measured cascade pipeline for graph bottleneck detection via Ollivier curvature. The four items previously marked "not yet tested" are now measured, with a reference Python implementation (graph-bottlenecks) shipped alongside: planted-truth generators, every baseline behind one harness, and a PyTorch Geometric transform. Measured outcomes: (1) a spectral Fiedler-boundary pre-screen cuts the edge universe to 0.3–1.1% on sparse graphs and takes the cascade from 10.3 s to 1.3 s at V=4000 at unchanged recall — and is worthless on dense graphs; (2) Sinkhorn confirmation matched the exact LP in 847 of 847 decisions but buys nothing on CPU; (3) incremental updates maintain exact agreement with full recomputation (17,606 of 17,606 labels) but beat a cascade re-run by only 2–3× in pure Python; (4) cascade-driven GNN rewiring is 10–14× cheaper, while SDRF-lite accuracy gains did not reproduce on Cora. Additional findings: threshold semantics collapse on sparse graphs (rank, don't threshold); the exact global min cut and effective resistance both fail on a stylised interbank core–periphery topology. An application map (banks, payment systems, fraud/AML, social networks, GNN training, plus seven further domains) is written against the measured failure modes. Every figure is produced by the published scripts; nothing is extrapolated. Raw outputs ship under results/.

exp1_baselines.py, exp2_sinkhorn.py, exp3_spectral.py, exp4_resistance.py, exp5_incremental.py, exp6_weighted.py, exp7_gnn.py, exp7b_gnn_conservative.py...
