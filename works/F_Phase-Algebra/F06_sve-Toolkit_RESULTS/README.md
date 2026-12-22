# F06 · sve

> The S.V.E. Phase Algebra toolkit: certified, dependency-free numerics where every solver returns a re-checkable "passport".

| | |
|---|---|
| Track | F · Phase Algebra & Certified Numerics (Rust toolkit) |
| Original DOI, latest version | [10.5281/zenodo.23816735](https://doi.org/10.5281/zenodo.23816735) (v0.8, 2026-10-30) |
| Concept DOI, all versions | [10.5281/zenodo.22762011](https://doi.org/10.5281/zenodo.22762011) |
| First published on Zenodo | 2026-09-15 |
| Zenodo usage on 2026-12-18 | 124 views · 114 downloads |
| Keywords | S.V.E.; Phase Algebra; singular value decomposition; Jacobi method; Clifford phasors; missing data; blind source separation; graph signal processing; linear attention; streaming subspace tracking; Rust; reproducible research |

## Files

- `F06_sve-Toolkit_RESULTS_v0.1.4.pdf`
- `earlier-versions/v0.1.0_23624750/RELEASE_NOTES.md`
- `earlier-versions/v0.1.0_23624750/ZENODO_SECTION_NOTES.md`
- `earlier-versions/v0.1.0_23624750/sve-0.1.0-f6f5b23.zip`
- `earlier-versions/v0.1.1_23640652/F06_v0.1.1_Phase_Algebra_Cave_Pneuma_Gravity.pdf`
- `earlier-versions/v0.1.2_23640751/F06_v0.1.2_Phase_Algebra_Cave_Pneuma_Gravity.pdf`
- `earlier-versions/v0.1.3_23640853/F06_v0.1.3_Phase_Algebra_Cave_Pneuma_Gravity.pdf`
- `supplementary/RESULTS.md`

`zenodo-original/` holds the original Zenodo description and full metadata of every version, unchanged.

## Versions

| Version | Published | DOI |
|---|---|---|
| v0.0 | 2026-09-15 | [10.5281/zenodo.22762012](https://doi.org/10.5281/zenodo.22762012) |
| v0.1.0 | 2026-10-24 | [10.5281/zenodo.23624750](https://doi.org/10.5281/zenodo.23624750) |
| v0.1.1 | 2026-10-25 | [10.5281/zenodo.23640652](https://doi.org/10.5281/zenodo.23640652) |
| v0.1.2 | 2026-10-25 | [10.5281/zenodo.23640751](https://doi.org/10.5281/zenodo.23640751) |
| v0.1.3 | 2026-10-25 | [10.5281/zenodo.23640853](https://doi.org/10.5281/zenodo.23640853) |
| v0.1.4 | 2026-10-28 | [10.5281/zenodo.23745732](https://doi.org/10.5281/zenodo.23745732) |
| v0.8 | 2026-10-30 | [10.5281/zenodo.23816735](https://doi.org/10.5281/zenodo.23816735) |

## Related works in this archive

- **F01** Phase Algebra I: Matrices as Clifford Multivector Networks & Phase-Rotor Methods for SVD and Joint Diagonaliza
- **F02** Phase Algebra II: Clifford Tabular Algebra - A Multivector Data Model for Relational Tables, Subspace-Coupled 
- **F03** Phase Algebra III: Out-of-Core Streaming and Canonical Factorization of Ultra-Large Data via Clifford Subspace
- **F04** Phase Algebra IV: Kernel. A Scriptural Motivation for Phase Tuning in the Singular Value Decomposition (Design
- **F05** Phase Algebra V: The Epistemic Engine — From Scriptural Heuristics and Rotor Calculus to Negative-Space Scienc
- **F07** NP → P → O(1)? Child → Adult → God: On the Ontology of Observer Passports, Geometric Lifts, and the Fallacy of
- **F08** The Language of Adam: an integral architecture for one typed language across modalities via Phase Algebra (wor
- **F09** ADAM: A Unified Language for Executable Ontologies and Proof-Carrying Revision [conept; prior art]

## Original Zenodo description (latest version, verbatim text)

*Research-release "as-is"; Pre-Art. More/Cleaner is on the way...

S.V.E. Phase Algebra: a certified, dependency-free numerical toolkit (work in progress).

What it is. A toolkit built around a Phase Algebra kernel (exact zero, the Absolute pair, rotor/versor words). Every matrix, signal and/or game position is treated as a sensor, and every solver returns not just an answer (e.g. an SVD) but a passport: what is resolved, what is blind, how far noise is amplified, a confidence statement and a certificate an independent witness can re-check. Every step is recorded in a white-box log with replay and bisection.

What is different from existing libraries.

- 
Zero third-party numerical dependencies in the runtime core. No LAPACK/BLAS/SciPy/numpy.linalg; kernels are written from scratch (Rust/C core with Python wrapper often). Classical libraries, mpmath and R are used only as test oracles.

- 
Bit-robust and reproducible. Results are bitwise identical for any thread count, behaviour is frozen by digests, and every sqrt/fma goes through an IEEE facade witnessed by exact integer arithmetic in debug builds.

- 
Extreme precision and range. Extended-range registers and an adaptive precision ladder (tested up to 54,272 bits) so that overflow, underflow and ill-conditioning are handled by design, not by luck. Built specifically for ill-conditioned matrices (scales 10^±300).

- 
Designed for fields where mistakes are expensive (extreme computing, complexity, large-scale logistics and planning): an answer without a certificate is not reported, and refuted ideas are published with their numbers (GO / GO bounded / NO-GO / PARK).

Scope (all on one Problem → PhaseWord contract). Certified SVD, solvers and pseudo-inverse; ODE/PDE/control; fluids and flux; graphs; mixed-integer optimization, planning and logistics (exact on small instances); statistics and guardians; smoothing splines; Phase attention and torch layers with native CPU kernels; exact chess/Go rules and certificates.

Initial tests and results (details in RESULTS.md). 839 tests passed, 4 skipped (macOS arm64, 2026-10-30). SVD fuzz of 1,200 matrices (sizes 1–300, scales 10^±300): 0 failures; Hilbert-400 error 3e-15 against mpmath. Certificate interval coverage 0.93–0.97 at nominal 0.95. Native attention kernels bitwise equal to reference for 1/2/4/8 threads. Graph solver within 1.05x of SuperLU. 10,000 random chess games: 0 illegal moves.

Status: work in progress. Large parts still need a systematic audit (errors possible) in particular to ensure that no module silently falls back to a classical routine in place of the Phase Algebra kernel. Do not use in safety-critical settings without independent verification. Explicit non-claims: no universal solver; no polynomial passage for NP-hard classes; no superiority over state-of-the-art chess/Go engines; learned copy and tiny-text are not achieved at the tested budget.

Reproduce: make pha-test (Docker), or pip install -e '.[test,notebook]', make svd-build, pytest -q.

License: S.V.E. Meta-License 5.5 (v6.0 signed, effective 2026-12-22 21:22 CET): share-alike & earnBIG-openly & free4Human4Ever. Details: https://doi.org/10.5281/zenodo.19373736
