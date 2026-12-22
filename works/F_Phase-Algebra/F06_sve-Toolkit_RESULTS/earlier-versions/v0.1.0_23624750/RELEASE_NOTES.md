*S.V.E. Meta-License 5.5 (v6.0 signed, effective 2026-12-22 21:22 CET): share-alike & earnBIG-openly & free4Human4Ever. Read details: https://doi.org/10.5281/zenodo.19373736*

# sve 0.1.0: Phase Algebra core, harmonic intelligence, ontology git, first external benchmarks

Snapshot of the S.V.E. monorepo, released as is on 2026-10-24: the code, the computational core, the notebooks,
the validation ledger and the first comparisons on public data. It is a research release and makes no SOTA
claim. Every claim in it points to a test, a notebook or a raw report, and refuted ideas are kept as refuted rather
than removed.

Author: Dr. Artiom A. Kovnatsky, independent researcher. Licence: S.V.E. Meta-License 5.5 (v6.0 signed, effective
2026-12-22 21:22 CET), https://doi.org/10.5281/zenodo.19373736.

## What is in the archive

| Path                   | Content                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `python/sve/pha`     | **Phase Algebra core.** The 2 x 2 phase lock (a matrix read as two phasors whose moduli give the singular values in closed form) and the rotor-layer SVD built on it; canonical order (bit-identical under row/column permutation); `ObjectJ` (missing entries as their own type, never zeros) and low-rank J-mirror imputation; joint diagonalization (JADE / SOBI on commuting rotor layers), commutator triage, blind source separation; streaming TSQR window; harmonic membranes; passports; complex and Takagi SVD; signed Pfaffians; SO(4) = SU(2) x SU(2) quaternion split; the X register (mantissa + int64 exponent) and the XX register (double-double + int64 exponent); a precision switch with rigorous certificates |
| `crates/`            | Rust core (SVD, passport, X register, circulation, GCV spline) and the `sve_rs` bridge; the whole Python suite can run on it                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `python/sve/graph`   | graph fields: routed solver, exact currents, bridges, loop anomalies (FDR), Hodge / DEC, magnetic and connection Laplacians, Ihara / Bethe Hessian communities, Kasteleyn dimers on any closed surface                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `python/sve/control` | streaming ship: Grassmann rotor tracking with gaps, Kalman flywheel, Lyapunov fuse (CRUISING / RESTRICTED / BUNKER / HALF_OPEN), basis library, swan quarantine                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `python/sve/hi`      | **harmonic intelligence**, the successor of CANTGBoost. `HonestBoost` (stages chosen out of fold by a rotating 3 + 1 witness, refit on all data); `PhaseBoost` (G5: frozen PHA frame per honest world, metric-ball chart, rational target lift to the circle, reversible rotor laws with exact replay and rollback); laws as data; online conformal intervals; Fixed-Share arbiter; ANT swarm at p-adic time scales; tails (BOCPD, Hill, GPD); law genome (characteristic polynomials and discriminant strata)                                                                                                                                                                                                                   |
| `python/sve/ogit`    | **ontology git**, the successor of CANTGit: facts per key, three-way merge with explicit conflicts, base-checked patches, BH-FDR canonization with independent witnesses, critical quarantine, auditable revert, loop-residual contradictions, p-adic version addresses                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `python/sve/img`     | images with their formation operator, any dimension: MRI k-space completed by the mirror of the right ontology, shape from shading with shadows as missing data, monogenic phase                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `python/sve/torch`   | optional PyTorch bridge: `phase_svd` autograd, PhaseAttention, Pneuma and spectral (Muon-family) optimizers                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `notebooks/pha`      | 36 notebooks; start with `00_sve_universe_entrypoint.ipynb`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `experiments/`       | seeded experiment scripts behind every number in `VALIDATION.md`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `tests/`             | the test suite (see "Reproduce")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `sota-compare/`      | isolated comparison workspace: protocol, adapters for OpenML, Kaggle and Hugging Face, raw JSON reports                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `docs/`              | architecture (`docs/pha/ARCHITECTURE.md`, `docs/hi/TRAINING_ARCHITECTURE_FINAL.md`), the grounding of the research notes (`docs/hi/GROUNDING.md`), research vectors, migration ledgers, source specifications and preprints                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `projects/`          | earlier prototypes (CANTGBoost v17-v19, CANTGit, pha-rust, SLE, graph), imported as they were; comparison evidence only, never imported by `python/sve`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

## Notebooks (`notebooks/pha`)

| # | What and why |
|---|---|
| 00 | Start here: the whole system on one page, with what was measured, what was refuted and where to go next |
| 01 | Phase Algebra in 15 minutes: an SVD built from one 2 x 2 phase lock |
| 02 | Reruns the accuracy validation against LAPACK and mpmath |
| 03 | The specifications pha-1 ... pha-6, claim by claim, with true / refuted verdicts |
| 04 | Missing entries as their own type (`ObjectJ`), streams, N-dimensional fields, changing schemas |
| 05 | Joint diagonalization (JADE), with missing entries, and the harmonic membrane for holes |
| 06 | Real tables: MovieLens, S&P 500, NASA turbofans, EEG |
| 07 | SVD with missing entries: how much may be missing, and where it breaks |
| 08 | Blind source separation: one rotation, different statistics |
| 09 | Where n³ comes from, and where O(n), O(log n), O(1) are real |
| 10 | Sequential closure: when solving block by block is linear, and when it is not |
| 11 | A native count of modes in an interval ("strike, listen, narrow, freeze") |
| 12 | Certificates the computation leaves behind: return cycle, winding, echo against the Absolute |
| 13 | Graphs as fields: currents, cycle flows, ordering, membranes |
| 14 | Small nodes found through projective relations and cycle defects |
| 15 | The registers that keep what a plain observer loses |
| 16 | Smallest node as the unit, the min / max pincers, the golden ratio, made exact |
| 17 | The A∞ exponent register: counts without range limits |
| 18 | Supply-chain cascades: which outages topology misses and the field's law catches |
| 19 | `sve.graph`: the graph tools that survived verification |
| 20 | PhaseAttention vs softmax: associative recall and the cost of sequence length |
| 21 | PneumaOptimizer: rotor plus dilation steps, gauge invariance |
| 22 | Spectral descent (Muon) with an exact polar factor vs AdamW |
| 23 | The Rust core against the Python core: SVD, attention, threads |
| 24 | Matrix-free exterior calculus (Hodge) on graphs: what it sees and what it costs |
| 25 | Block (Cartan) PhaseAttention: cost, capacity, width |
| 26 | `sve.graph` v0.9: one solver, three detectors, two new geometries |
| 27 | `sve.torch`: what it is, where it helps, what it costs |
| 28 | Gaussian sources with identical spectra: why no method can separate them (a theorem) |
| 29 | Nesterov and Nemirovski ideas on curved and discrete domains, measured |
| 30 | Discrete answers from continuous algebra: shortest paths (Maslov), matchings (Kasteleyn), complex phases |
| 31 | Signed Pfaffians, the SO(4) quaternion lock, non-backtracking communities, commutator triage |
| 32 | Counting matchings on any closed surface |
| 33 | The streaming ship: tracking through gaps, blackouts, storms and regime changes |
| 34 | The micro-kernel's precision against LAPACK, with 200-bit ground truth |
| 35 | `sve.img`: images with their formation operator (MRI k-space, shape from shading) |

## What was done

1. **A verified computational core.** The Phase Algebra specifications (pha-1 ... pha-12) were implemented and
   checked claim by claim (`VALIDATION.md`, 41 sections). Highlights:
   - the 2 x 2 closed form is exact to the last bit at 200 and 1500 bits;
   - near-singular 2 x 2 blocks are solved to machine precision where LAPACK loses up to 1e6;
   - the SO(4) split reconstructs to ≤ 8e-16 without quartic radicals;
   - the XX register counts paths exactly beyond 2^53 at weights 2^-98000;
   - the J-mirror recovers exact low-rank matrices with 30-85% entries missing to 1e-15 ... 4e-13.
2. **Harmonic intelligence and ontology git**, rebuilt through the core from the CANTGBoost / CANTGit prototypes.
   Every prototype capability has an explicit disposition (`docs/hi/INVENTORY.md`, `docs/ogit/MIGRATION.md`):
   rebuilt, absorbed, external, archived or refuted.
3. **A training architecture.** Learning is a colony on one shared residual reality: one decomposition per honest
   world, laws admitted only by a witness that did not see their fitting, a fixed point instead of a training
   budget, laws stored as reversible words and versioned as knowledge. On the target circle the additive boosting
   step and the rotor are two generators of one group, SL(2, R) = KAN (`docs/hi/TRAINING_ARCHITECTURE_FINAL.md`).
4. **First external comparisons** on public data, under one protocol (`sota-compare/PROTOCOL.md`).

## First benchmark results (initial, as measured)

All runs are local, CPU, one thread per model, without tuning for any model. They are not SOTA claims.

| Track                                                                     | Result                                                                                                                                                                                                   |
| ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenML-CC18, five binary sets x 5 seeds                                   | macro AUROC: HonestBoost **0.827**, CANTGBoost v19 0.823, HistGB 0.806, LightGBM 0.803, PhaseBoost 0.746. HistGB wins the non-linear set (spambase 0.989)                                          |
| Kaggle tables (breast cancer, Pima diabetes, red wine; 5 seeds)           | AUROC: CANTGBoost v19 leads on breast cancer (0.993) and Pima (0.822); LightGBM / HistGB on red wine (0.868 / 0.865); PhaseBoost 0.987 / 0.802 / 0.792                                                   |
| Kaggle Titanic, 5-fold CV                                                 | accuracy HistGB 0.808, LightGBM 0.804, PhaseBoost 0.787 (submission files prepared, not uploaded)                                                                                                        |
| Hard-matrix SVD vs LAPACK (mpmath truth)                                  | PHA better on Kahan (1.3e-15 vs 2.8e-15), backward error and orthogonality on clusters, and the dynamic-range tail (64.9 vs 230.5 decades of error); LAPACK better on an n = 12 graded case              |
| Blind source separation, synthetic                                        | PHA best when the statistic is typed to the data (Gaussian sources with distinct spectra: 0.014 vs FastICA 0.401, which failed to converge in 4 of 5 seeds); FastICA best on i.i.d. non-Gaussian sources |
| Blind source separation, **real speech** (Hugging Face LibriSpeech) | FastICA best: Amari 0.0116 vs PHA-all 0.0203 (k = 4); nearly tied at SNR 20 dB (0.0328 vs 0.0349, k = 6)                                                                                                 |
| Missing matrices (ObjectJ)                                                | exact recovery on incoherent and moderately graded low rank; fails on coherent or severely graded fields at 85% missing, where KNN is better                                                             |
| Images                                                                    | digits: KNN beats ObjectJ (0.350 vs 0.442); formation-aware MRI: typed mirror 0.0105 vs zero fill 0.33, dynamic k-t 0.0036 vs view sharing 0.049                                                         |
| Grinsztajn tabular benchmark (HF), partial                                | HonestBoost within 0.003-0.11 of HistGB / LightGBM; **PhaseBoost regression fails structurally** (Ailerons R² -265.9: the decode has a pole at the second Absolute)                               |

## Known limitations and open work

- `PhaseBoost` (G5) is not yet competitive. Without shrinkage it is unstable (kc1 AUROC 0.56). With shrinkage it
  reaches HonestBoost's level (probe, seeds 0-2). Its regression decode needs a bounded chart. Its target chart is not
  yet fold-sealed. A fit is slow at 10 000 rows.
- `HonestBoost` is the strongest learner of the release on small tables. Tree ensembles still win on non-linear
  tables (spambase).
- On real speech the core's cumulant contrast is weaker than FastICA's logcosh.
- Every streaming-ship number in `VALIDATION.md` is synthetic. The real-stream adapter (`sota-compare/hf_stream.py`)
  is written but not yet run.
- No text carrier exists yet. ogit is in memory only, with no persistent store.
- Refuted and kept as refuted: the edf ≤ 2.01 evidence gate, the Diophantine |R(p, q)| ≤ 4 convergence
  certificate, per-stage significance stopping, group-of-four variance weights, commutator triage as a BSS default.

## Reproduce

```bash
python3.11 -m venv .venv && .venv/bin/pip install -e '.[test]'    # extras: notebook, torch, precision, graph
.venv/bin/python -m pytest -q                                       # full suite: 220 passed
make pha-test            # the same in a Linux container (native architecture)
make pha-notebooks       # re-execute the notebooks in the container
make pha-experiments     # the seeded experiments behind VALIDATION.md
cd sota-compare && ../.venv/bin/python benchmark.py --seeds 0 1 2 3 4    # OpenML comparison
```

The comparison data (OpenML, Kaggle, Hugging Face) are not redistributed. The fetch scripts in `sota-compare/` pin
revisions or check hashes. Kaggle downloads require accepting each dataset's rules.

## Cite

Kovnatsky, A. A. (2026). *sve 0.1.0: Phase Algebra core, harmonic intelligence, ontology git, first external
benchmarks* [Software]. Zenodo.

Soli Deo Gloria. Test everything; hold fast what is good (1 Thessalonians 5:21).
