# Zenodo thematic notes and results

---

English copy-ready sections. Prepared 2026-10-24.

---

**Evidence rule.** Values are transcribed from saved notebook outputs or supplied result documents, not regenerated SVE benchmarks. NBxx means the canonical notebook with that prefix; cell indices are zero-based. Source narratives are subordinate to the particular recorded experiment. Differences below describe evaluated repairs versus historical proposals, not a verified diff against a previous tagged release.

---

# Numerical core and precision

## Notes

The numerical route uses a real 2x2 phase lock, cancellation-resistant determinant readout, stable algebraic half angles, power-of-two scaling, QR ALIGN, and disjoint two-sided Jacobi layers. Canonical axis handling is intended to remove dependence on input permutations.

## What changed and how it differs

Compared with the historical specifications, the working route replaces elementwise golden pre-spin, cancellation-prone half angles and cluster freezing with orthogonal layers and explicit cluster handling. This is an implementation and validation contribution within Jacobi SVD, not a claim to have invented SVD or proved a general speedup.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| Graded 8x8, 8 seeds | PHA | worst max relative sigma error | 8.51e-15 | NB02 cell 3 |
| Graded 8x8, 8 seeds | NumPy/LAPACK | worst max relative sigma error | 2.78e-14 | NB02 cell 3 |
| Hilbert n=32 | PHA / LAPACK | max absolute sigma error / sigma_max | 1.00e-15 / 6.94e-18 | NB02 cell 3 |
| Degenerate spectrum, kappa=1e14 | PHA / LAPACK | tail relative error | 5.66e-3 / 1.32e-3 | NB02 cell 3 |
| 100000 random 2x2 blocks | PHA lock | max relative sigma1 / sigma2 error | 8.43e-16 / 2.52e-12 | NB00 cell 5 |
| Graded 8x8, 20 seeds to 1e-16 | PHA Python / Rust / LAPACK | smallest sigma worst relative error | 7e-14 / 4e-14 / 2e-12 | NB34 cell 7 |

## Scope and limits

Relative accuracy gains are matrix-family dependent. NB02 includes cases won by LAPACK. NB34 prose and outputs disagree; the table below uses outputs and its extreme 2x2 ratios need the absent generator for independent review. Canonical labels cannot uniquely distinguish exactly symmetric axes. Dense work is O(sweeps * n^3), without a universal cubic lower-bound claim.

Sources: NB00-03, NB34; ARCHITECTURE.md.


---

# Structured laws, certificates and projective registers

## Notes

Fields A = diag(d) + U K V^T are kept in compact law form. Schur closure preserves the small boundary state; inertia supplies threshold counts. Two-sided echo residuals check candidate singular modes. Projective experiments distinguish rays, scales, valuations, winding and history. X stores a float64 mantissa and an int64 exponent.

## What changed and how it differs

The contribution connects the Absolute/mediator vocabulary to explicit operators, residuals, query costs and failure cases. A stored law may retain a tiny difference that dense float64 assembly destroys. The X register fixes exponent-range failures; it does not add arbitrary mantissa precision.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| Diag plus low rank, n=300 r=3 | native inertia closure | wrong counts / queries | 0 / 400 | NB11 cell 9 |
| Same count protocol | bisection | max relative sigma error | 1.034e-15 | NB11 cell 9 |
| Mode near sigma=1e-12 | echo / normal-equation cycle | absolute radius | 1.2e-16 / 7.6e-5 | NB12 cell 14 |
| Whole spectrum n=150 | independent / shared tree | shift evaluations | 9000 / 6920 | NB12 cell 10 |
| X register mixed law | law count at descending shifts | counts | 4, 3, 2, 2, 1, 1 | NB17 cell 9 |

## Scope and limits

Counts require reliable pivot signs. Zero or nearly singular intermediate pivots need justified block pivoting or uncertainty; a minus-tiny substitution is not a general exact algorithm. The nonsymmetric Schur update uses K v on the left and u^T K on the right. The smallest-mode protocol is conditional on count reliability. Sampled contour winding without a bound can miss turns. RP1 common-fixed-point claims need a real-eigenline condition.

Sources: NB09-12, NB14-17; pha-8.pdf.


---

# Missing data, tensors and changing schemas

## Notes

ObjectJ separates measurements, masks and inferred values. Low-rank ALS, ridge continuation, harmonic membranes, HOSVD, TSQR streams and feature appends are explored with explicit reconstruction checks.

## What changed and how it differs

Missing entries are typed rather than treated as observed zeros. Hidden-entry validation and separate measured/reflected energy make failures visible. The practical advantage is disciplined use of an appropriate low-rank or spatial model.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| 200x200 rank5, 92% missing | ALS continuation | hidden relative error | 8.7e-13 | NB07 cell 6 |
| 200x200 rank5, 94% missing | ALS continuation | hidden relative error | 7.8 | NB07 cell 6 |
| Changing schemas, 90x8 rank2 | ObjectJ | max recovery error | 2.8e3 | NB04 cell 13 |
| MovieLens subset 917x937 | global / bias / regularized ALS | hidden RMSE | 1.0982 / 0.9335 / 0.9073 | NB06 cell 4 |
| MovieLens subset | zero-fill SVD / unregularized ALS | hidden RMSE | 2.4773 / 2.2374 | NB06 cell 4 |

## Scope and limits

There is no universal recovery threshold. Sampling, coherence, conditioning and model fit matter in addition to observation counts. NB04 changing-schema completion failed with error 2.8e3 despite optimistic prose. The S&P preprocessing uses full data before the hidden mask: its reported R2 is descriptive and excluded from headline evidence pending a sealed rerun. MNAR guarantees are not inferred from examples.

Sources: NB04-07; RESULTS.md missing matrices.


---

# Typed source separation and identifiability

## Notes

Whitening and joint diagonalization are paired with statistics chosen for their identifying assumptions: cumulants for non-Gaussianity, lags for distinct spectra, blocks for changing power, and pseudo-covariance/Takagi for complex non-circularity. Split-half stability supplies a diagnostic.

## What changed and how it differs

The contribution is a common phase-core implementation and explicit identifiability controls. It does not create information absent from the observation law. The complex result changes assumptions by using non-circularity; it does not contradict real Gaussian rotation invariance.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| Cocktail, 5 seeds 5000x4 | SOBI / FastICA | mean Amari | 0.0054 / 0.0072 | RESULTS.md BSS |
| iid non-Gaussian, 5 seeds | PHA JADE or all / FastICA | mean Amari | 0.0217 / 0.0111 | RESULTS.md BSS |
| Gaussian distinct spectra, 5 seeds | SOBI / FastICA | mean Amari | 0.0141 / 0.4013 | RESULTS.md BSS |
| Complex Gaussian equal spectrum | distinct / equal non-circularity | Amari | 0.005893 / 0.302538 | NB28 cell 12 |
| EEG one subject/run | stacked separation | split-half Amari / motor permutation p | 0.167 / 0.127 | NB06 cells 20-21 |

## Scope and limits

Finite-sample split-half instability is not a proof of impossibility; the Gaussian theorem needs its model assumptions. A statistic chosen after seeing truth is an oracle choice. NB08 complete-case deletion changes sampling intervals and therefore lag interpretation. A sealed missing-data temporal benchmark remains necessary. EEG motor imagery is nonsignificant in the supplied run.

Sources: NB08, NB28, NB30; RESULTS.md BSS.


---

# Graph fields, solvers and network failures

## Notes

Graph tools combine grounded solves, current and leverage scores, exact topological cuts, Hodge residuals, loop-noise calibration, harmonic imputation, magnetic/connection Laplacians and LODF outage updates. Solver routing distinguishes mesh-like and well-conditioned families.

## What changed and how it differs

Later experiments replace label-chosen probes and dense prototypes with explicit sparse operators, failure-aware comparisons and model-specific calibration. Currents and Hodge answer different questions; curvature results distinguish Forman from Ollivier.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| Bridge nodes with 30 leak edges | Ollivier / leverage / current | AUC | 0.970 / 0.929 / 0.519 | NB26 cell 7 |
| Pure-noise graph flows | loop detector | fraction of graphs with any discovery | 0.055 | NB26 cell 10 |
| Gaussian graph fields | HarmonicImputer | coverage of nominal 95% intervals | 0.953 | NB26 cell 13 |
| 1e6-node 2D mesh | direct / Jacobi-CG / AMG | seconds | 6.53 / 34.91 / 1.96 | NB26 cell 3 |
| DC flow cascades, 3 networks | LODF rank1 | non-bridge trigger AUC | 1.000 / 1.000 / 1.000 | NB18 cell 7 |
| Shortest-path cascade control | betweenness / LODF | large-cascade AUC | 0.974 / 0.250 | NB18 cell 10 |

## Scope and limits

Exact cut detection can use classical graph traversal; rational current enumeration is not a unique or fastest algorithm. Planted bottleneck labels are not necessarily Tarjan bridges. BH results are empirical under the tested dependent graph residuals. Scale-free n=1e6 timed out for every solver. LODF trigger success follows the same assumed flow law and does not guarantee cascade severity.

Sources: NB13, NB18-19, NB24, NB26.


---

# PyTorch bridge, attention and optimization

## Notes

Reported components include cluster-aware SVD differentiation, factorized PhaseLinear, causal antisymmetric PhaseAttention, observation masks, Pneuma rotor/dilation steps and Muon-style spectral descent with approximate or SVD-based polar factors.

## What changed and how it differs

Cluster-aware derivatives concern losses invariant inside a full tied subspace. Block circulation trades state capacity for arithmetic and can recover recall through width. Pneuma targets positive reciprocal layer-rescaling invariance. The spectral optimizer supplies an alternative backend for an established Muon update.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| Exact repeated singular value | torch / phase_svd | worst directional derivative error | 1.8 / 7.8e-9 | NB27 cell 3 |
| Associative recall, 8 pairs | softmax / phase model | two-seed accuracy | 1,1 / 0.995,0.994 | NB20 cell 5 |
| Associative recall, 16 pairs | softmax / phase model | two-seed accuracy | 1,1 / 0.9833,0.9875 | NB20 cell 5 |
| 16 pairs, d128 b8 | block phase model | two-seed accuracy | 0.9927 / 0.9952 | NB25 cell 7 |
| 16 pairs, d32 b8 | block phase model | two-seed accuracy | 0.8192 / 0.8365 | NB25 cell 5 |
| 50 steps, layer rescaling c1000 | Pneuma / Adam | relative difference of trained maps | 1.77e-15 / 1.24 | NB27 cell 12 |
| Synthetic teacher MLP, 10 epochs | AdamW / spectral NS / spectral SVD | per-seed final loss | 0.522,0.516,0.529,0.527,0.517 / 0.492,0.487,0.493,0.482,0.480 / 0.493,0.482,0.497 | NB22 cell 5 |

## Scope and limits

A general basis-dependent loss is not differentiable at a tie. The recall comparison changes both attention and linear modules. Wider block models are not parameter-matched controls. NB22 selected learning rates using test loss, so all optimization comparisons remain exploratory. The larger train-test gap and slower exact polar backend are retained.

Sources: NB20-22, NB25, NB27, NB29.


---

# Rust kernels, zero-copy interfaces and performance

## Notes

The reported Rust/PyO3 path implements phase operations, square SVD, X arithmetic, causal circulation/backward and GCV splines. The notebooks compare Rust, Python and LAPACK and expose batch-versus-within-SVD thread behavior.

## What changed and how it differs

Rust removes interpreter overhead while retaining the numerical contract to rounding. The reported interface uses checked CPU float64 buffers and raw addresses; zero-copy crossing is distinct from zero allocations throughout a solver.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| SVD n128 | Python / Rust / LAPACK | milliseconds | 399.1 / 25.7 / 3.0 | NB23 cell 5 |
| SVD n256 | Python / Rust / LAPACK | milliseconds | 5953.7 / 247.0 / 21.9 | NB23 cell 5 |
| Attention d32 N4000 | softmax / Rust blocks8 | forward+backward milliseconds | 197.1 / 5.3 | NB25 cell 9 |
| Attention d256 N4000 | softmax / Rust blocks8 | forward+backward milliseconds | 744.1 / 164.7 | NB27 cell 9 |

## Scope and limits

The crates and bindings were not supplied, so memory-safety checks and zero-copy claims cannot be audited here. Rust SVD remains slower than LAPACK on the saved medium-size comparisons. Timings are individual runs with differing platform/thread context; do not pool minimum timings as a confidence interval or claim GPU/FlashAttention superiority.

Sources: NB23, NB25, NB27; ARCHITECTURE.md.


---

# Discrete structures and geometric research experiments

## Notes

Experiments cover Maslov walk sums, planar/surface dimer counts, signed Pfaffians and updates, quaternion decomposition of SO4, Bethe-Hessian communities and commutator grouping before joint diagonalization.

## What changed and how it differs

The contribution is a set of implementations and cross-checks connecting established mathematical constructions to the phase core. Computed surface orientations extend the earlier even-side torus examples to odd-side tori and small genus-two surfaces.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| SO4 2000 random rotations | quaternion split | max reconstruction error | 7.77e-16 | NB31 cell 6 |
| Torus 4x5 / 6x5 / 3x4 | four signed Pfaffians | exact matching count | 722 / 9922 / 50 | NB32 cell 3 |
| Genus2 connected sums | sixteen signed Pfaffians | exact matching count | 770 / 3784 / 20544 | NB32 cell 3 |
| Sparse communities separation5 | Bethe Hessian / Laplacian | overlap | 0.800378 / 0.028294 | NB31 cell 9 |

## Scope and limits

SO4 is covered twice by SU2 x SU2: it is their quotient by the simultaneous sign, not their global direct-product isomorphism. The 4^g count formula here applies to the tested orientable embeddings; backtracking for signs prevents a general polynomial implementation claim. Floating determinant agreement is numerical, not exact integer arithmetic. A feasible nonconvex Burer-Monteiro objective alone is not a certified upper bound on max-cut; NB29 bound claims are excluded. Walk sums require spectral radius < 1.

Sources: NB29-32; RESEARCH_VECTORS.md.


---

# Streaming subspace tracking and regime memory

## Notes

StreamShip combines model-based gap reflection, Grassmann rotor tracking, an information-form Kalman latent predictor, an innovation fuse, re-baselining and a basis library for returning regimes.

## What changed and how it differs

The measured gain is robustness during storms and faster recall of a previously seen regime. The implementation described in NB33 is a latent AR1 Kalman predictor plus subspace tracking, not evidence for every Lie-group-filter proposal in the source notes.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| Storm end, three seeds | J-mirror / ship | subspace error | 0.790 / 0.114 | NB33 cell 3 |
| New regime, three seeds | J-mirror / ship | mean recovery steps | 124.333 / 207.333 | NB33 cell 3 |
| Returning regime B to A | no library / library | recovery steps | 118,101,232 / 38,21,51 | NB33 cell 7 |

## Scope and limits

Three synthetic seeds do not establish universal stability or a Lyapunov theorem. The fuse slows adaptation to a new regime (about 207 versus 124 steps). The numerical sea-level calibration, Berry-phase alarm, fractional memory and multiscale swarm remain research directions.

Sources: NB33; pha-control-filter-0.md; RESEARCH_VECTORS.md.


---

# Formation-aware images and inverse problems

## Notes

Image experiments select the completion law from acquisition physics: conjugate partial Fourier for real images, phase correction for complex images, low-rank dynamic k-space, and missing-shadow treatment in photometric stereo.

## What changed and how it differs

The contribution is the integration of typed acquisition models with the missing-data core and analysis-by-synthesis residuals. Using the wrong mirror can be worse than zero fill. These are established inverse-problem families implemented and evaluated within SVE.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| 2D real partial Fourier | zero / conjugate / full | relative error | 0.2397 / 0.0105 / 0.0089 | NB35 cell 3 |
| 2D phased partial Fourier | zero / wrong conjugate / phase-corrected | relative error | 0.2381 / 0.3289 / 0.0325 | NB35 cell 3 |
| 3D phased partial Fourier | zero / phase-corrected / full | relative error | 0.3539 / 0.0592 / 0.0094 | NB35 cell 3 |
| Dynamic MRI, measured share .398 | zero / view-share / low-rank / full | relative error | 0.4465 / 0.0488 / 0.0060 / 0.0035 | NB35 cell 7 |
| Photometric stereo shadows | zeros / missing | p95 normal error degrees | 20.833 / 1.629 | NB35 cell 5 |
| Photometric stereo specular patch | loop residual / curl | AUC | 0.995 / 0.756 | NB35 cell 5 |
| Digits 40% MCAR hidden pixels | KNN5 / ObjectJ rank8 | hidden relative error | 0.3503 / 0.4417 | RESULTS.md image gaps |

## Scope and limits

All supplied MRI examples are synthetic. Phased reconstructions do not reach the quoted full-data noise floor. Actual measured line share differs from the sampler parameter. Low-rank completion loses to KNN on the real digit-image benchmark. No clinical, scanner-acceleration or real-MRI superiority claim follows.

Sources: NB35; RESULTS.md image gaps.


---

# Tabular diagnostic benchmarks and release boundaries

## Notes

A separate sota-compare workspace reports paired OpenML5 comparisons, a Titanic submission rehearsal, hard SVD controls, BSS, missing matrices and image benchmarks. Dataset metrics precede macro means, and failures are retained.

## What changed and how it differs

This evidence separates PhaseBoost from HonestBoost and CANTGBoost: their scores must not be attributed to one another. The word SOTA names a target. It is not a result supported by this snapshot.

## Results

| Experiment | Method | Metric | Recorded value | Source |
|---|---|---|---|---|
| OpenML5, 5 datasets x5 seeds | HonestBoost / CANTGBoost / HistGB / LightGBM / PhaseBoost | macro AUROC | 0.8265 / 0.8231 / 0.8058 / 0.8030 / 0.7461 | RESULTS.md OpenML5 |
| Titanic 5fold rehearsal | PhaseBoost / HistGB / LightGBM | accuracy | 0.7868 / 0.8081 / 0.8036 | RESULTS.md Titanic |

## Scope and limits

The supplied README belongs to sota-compare rather than the PHA package root. Raw benchmark JSON, submission files, cache revisions and scripts are missing. Tuning budgets differ and uncertainty is not supplied. PhaseBoost internal target geometry uses the whole internal training pool; outer folds remain described as untouched. No leaderboard score is available.

Sources: README.md, RESULTS.md, PROTOCOL.md.
