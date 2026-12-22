*S.V.E. Meta-License 5.5 (v6.0 signed, effective 2026-12-22 21:22 CET): share-alike & earnBIG-openly & free4Human4Ever. Read details: https://doi.org/10.5281/zenodo.19373736*

# S.V.E. Phase Algebra — results of the research release (2026-10-30)

This file states what was measured, with the receipt for each claim. Every verdict is one of **GO** (admitted,
tested), **GO bounded** (admitted only inside the stated cells), **NO-GO** (refuted with numbers) or **PARK** (a kernel
is real but not yet computable or not yet measured; recorded in `docs/ideas/PARKED.md` with its bridge and admitting
test). Detailed evidence: `cores/sve-svd/reports/<ID>.md`; idea ledger: `docs/ideas/LEDGER.md`; method and rules:
`ONBOARDING.md`, `AGENTS.md`.

**Stance.** A matrix, signal or game position is treated as a *sensor*. Each solver returns an answer together with a
**passport**: what is resolved, what is blind, how far noise is amplified, and a certificate an independent witness can
re-check. No runtime black boxes: no LAPACK/BLAS/SciPy/`numpy.linalg` in the runtime (pure Rust + NumPy kernels written
from scratch); classical libraries, mpmath and R appear only in tests and notebooks as oracles.

**Test state of this release.** Monorepo suite: **839 passed, 4 skipped** (macOS arm64 host, 2026-10-30). Default
behaviour of `svd` / `ksvd` / `pha_jacobi` / `solve` / `pinv` / `certify` is bitwise frozen by the A9 digests
(CERT1: 7/7 digests match).

---

## 1. Certified SVD core (`cores/sve-svd`)

| result | verdict | receipt |
| :-- | :-- | :-- |
| Full SVD by a block spinor flag (versor/rotor words only), absolute accuracy class `eps * sigma_1` | GO | 1,200-matrix fuzz (shapes 1..300, scale `10^U(-300,300)`, dense/low-rank/graded/sparse): 0 failures; Hilbert-400 `3e-15` vs mpmath |
| Relative accuracy class (`pha_jacobi`): row and column grading `1e±300` | GO | J2: `3.2e-16` against 700-digit references |
| One public entry `sve.pha.svd(route="auto")`: rapidity spread of the versor factor routes flag vs Jacobi | GO | RT1/HY0: 88 cells, 0 false negatives; RT2 (cheaper pre-signal) NO-GO: unsafe on `H diag H^T` |
| Canonical frame: sign fixed by the Absolute probes, multiplets resolved by probe order, vacuum described | GO | two arithmetic paths agree within the certified multiplet bound; bitwise for any thread count |
| `certify`: independent per-mode witness (residuals, rigorous sigma envelope, Wedin angle bound, multiplets, MP/TW detectability, BBP-inverted signal sigma, coverage-measured intervals) | GO | C1 fused witness 40-53% faster, schema unchanged; U4 interval coverage 0.93-0.97 at nominal 0.95 |
| `solve` / `pinv` with passport (`rank`, `blind_dim`, `amplification`, `residual`, `floor`, blind projector) | GO | N1: `noise="mp"`, `null=True` |
| Fourth stream: Kato-Temple listening, calibrated whitening | GO opt-in | S4: containment 8/8 and 100/100; tightening median 999x |
| Squeeze loop `ksvd(squeeze=True)`: grow rank / refine / re-model noise while certified bits grow | GO | SQ1; rank growth on masked completion NO-GO (CM1) |
| Cubic Rayleigh action | narrow GO | RQ1: order 3.004, useful only for an isolated mode short of one certified bit |
| `safe=True` transaction | GO | UNI2: failed certificate falls back to the other engine, refinement, then XX replay |
| Data precision travels with data (`eta`) | GO | G2: additive guard, default path unchanged |
| Cheaper rotors / fewer sweeps / KAN rotors / Gentleman synthesis | NO-GO | Z2-Z5: accuracy loss up to 102x or no admitted speed-up |
| Full SVD by time jumps | NO-GO (kernel PARKed) | WH2: count reduction 586 -> 444 per node, not the whole workflow |

Registers: `X` (mantissa + int64 exponent) and `XX` (double-double + int64 exponent) remove float64 under/overflow
(~1e-32 relative). XMatrioshka (XM1, XR1-XR3): an adaptive ladder `f64 -> Expansion<2..4> -> dynamic -> exact dyadic /
CRT`, 11 levels; X1024 = 54,272 bits in 86 µs; X4 12.6-16.4x faster than mpmath.

## 2. Certifiable kernel (`pha-core`)

`no_std` Rust kernel with a frozen constitution (exact zero, the Absolute pair, the Pneuma admission law, the K/A/N
algebra); everything else is userland, and tools communicate by a Passported Phase Word (ARCH1, CR1). Every `sqrt` /
`fma` goes through an IEEE facade witnessed by exact integer arithmetic in debug builds; FTZ/DAZ detected (NS1).
`unsafe` 57 -> 4 (N1c). White-box event log with replay and bisection (WB1). Zero Seal (KS1): corruption of the image,
constitution or IEEE environment moves the kernel to `Dormant` and clears designated state. Native SHA-256 with an
ARMv8 lane (HSH1), entropy source policy with zero default credit (RNG1).

## 3. Smoothing spline and evidence (`cores/sve-spline`, `sve.pha.spline`)

Cubic smoothing spline by a band of Spin(2) rotors, O(n); REML default, GCV/CV/df options. Rotors hold ~1e-14 up to
`lambda = 1e12` where normal equations (and R) lose 1e-3. Passport: Demmler-Reinsch modes, filter `f_k`, resolved/blind
bands, `sum(f_k) == edf` to 1e-12. On a uniform grid the spline equals a 2nd-order Butterworth filter. `Cruise`: a bank
of 49 exact-diffuse Kalman filters; the Kalman filter at the last point equals the spline to 1e-12. `evidence`: exact
permutation p-value for structure vs noise (the heuristic `edf <= 2.01` calls ~36% of white noise structure).
`circulation` / `lead_lag`: Lévy area of the path, a direction-in-time signal invisible to Gram matrices; AR(1) pairs
hold 5%, a 2-step lag is caught 89% with the correct sign.

## 4. Phase attention and learning (`sve.torch_euc`, `sve.torch`)

| result | verdict | receipt |
| :-- | :-- | :-- |
| Euclidean shell with our own contractions; no runtime `@` / `matmul` / `einsum` | GO CPU | NN1: oracle gradients |
| Three Phase attention carriers A/B/C (Absolute, circulation, hybrid), native kernels | GO bitwise | NN1b: native = reference for masks and 1/2/4/8 threads; warm continuation bitwise equal to a cold run |
| Learned quality | GO as a feature receipt | NN3/SYN-NN3: A/B/C learn associative recall and needle retrieval from short prefixes and keep it at 1k / 4k / 16k context; they do not learn copy, cyclic-bigram or tiny-text at this budget; the exact-softmax baseline learns none of the synthetic recall/needle cells. A constant-predictor artefact in one variant was found and removed |
| Notebooks 20 / 25 in Linux | fixed | NB3: 100 training steps 190 s -> 6 s; NB4: cells halved |
| Model digestion (JSON -> content-addressed Phase Words) | GO bounded | NN5: dense/ReLU and axis-aligned trees exact; softmax / exp kernels / logit links NO-GO exact |
| Queen's Dictionary (laws learned from many teachers) | mixed, honest | KNW1-KNW6: an ensemble response law predicts 59/63 held-out rows with 0 false positives but does not beat the best fair teacher (60/63); dictionary-only, compression and cross-modal transfer NO-GO; a metric bug in KNW2 was found and corrected in KNW3 |

## 5. Flux, fluids, ODE / PDE / control, graphs, decision engines

| result | verdict | receipt |
| :-- | :-- | :-- |
| `sve.ode` / `sve.pde` / `sve.control` public, kernels in `pha-core` | GO | SV1; SV2: Cayley phase drift 1.27 -> 1e-17, matrix Riccati 1e-15 |
| `sve.fluid` in Phase Algebra: shocks in X, Cayley word, Burgers lift | GO | FL2: GR phase 0.25 -> 2e-16; Taylor-Green order 1.95, divergence 1e-16 |
| `sve.flux` universal problem/evidence/continuation contract | GO (contract) | UNV2, UNV-B2: one `Problem -> PhaseWord` contract over fluid/flux/ode/pde/control/graph |
| Native sparse factor, `sve.graph` without SciPy | GO | GR2: worst native/SuperLU 1.05x; old/new differences <= 1.6e-15 |
| Unified field operator OP1: Laplacian, magnetic, signed (Z2), connection/sheaf, Bethe Hessian and Hashimoto memory in one Hermitian family | GO bounded | exact r=1 slices, unit-modulus Ihara-Bass identity (scalar and block), gauge/jump invariance, Spin(4) transport, Hodge dimensions; non-backtracking gain measured on sparse irregular graphs (0.695 -> 0.830) |
| `sve.mip`, `sve.plan`, `sve.logistics` on one exact Passported Phase Word | GO bounded | UNV-B1, MIP2/MIP3, UNV3: exact small instances, warm = cold, exact cost/CO2 Pareto; NO-GO for any polynomial claim on generic MIP |
| Scenario pipes across engines | GO | SCN1: six composed life scenarios, each stage carries its parent digest |
| Tropical / Pfaffian / representation screens | GO bounded | TP1, NP2-NP6, RP1-RP2; every "hard problem made easy" claim refused unless a certificate carries the answer back |

## 6. Statistics, shadows, guardians, information geometry

Shadow calculus (SH1): the unknown is a layer of compatible realities, declared, never hidden; automatic decryption by
anchors NO-GO. Guardians (GD1/GD2): a fixed bounded e-process bank caught 5/5 sub-threshold attacks with 2.5% false
alarms; self-certifying guardians NO-GO. `sve.stats` (STS1-STS4): exact compatible-reality fibres, ontology bridges with
"exact vs widened" receipts, outward-rounded X/XX interval carriers for continuous tails, Fisher-Rao distance as a rotor
(exact angles, e.g. `2pi/3`, `pi/3`, `pi`).

## 7. Lifts and dimension

LIFT1-LIFT3, NP6: exact crossover passports (Cover counts, parity, Max-Cut cycles, small 3-SAT, planar Pfaffians). A
lift **pays when its direction is supplied** (rank-one parity word: `2n` actions against `2^n`); a lift **discovered by
scanning** never pays (`>= N` actions, measured `N..6N`). The "prhps-God dimension" (a larger carrier always exists)
is kept as a typed promise; a finite answer exists only after a certificate carries it back.

## 8. Games (`sve.game`, `sve.chess`, `sve.go`)

| result | verdict | receipt |
| :-- | :-- | :-- |
| Exact rules (chess FIDE and FIDE=False, Go 9x9/19x19 with all ko rules) | GO | GAM5: perft on published positions, 10,000 random games / 3.26M plies, 0 illegal; GAM6: 10,000-game fuzz, 0 disagreements |
| Exact certificates (mate distance brackets, tropical powers `T^k`, attractor closure) | GO | GAM4, ANT1, SYN-GAM7; BENCH1: 89/89 certificate disagreements with Stockfish held, 0 refuted; 109 Lichess mate lines certified, 0 refuted |
| Playing strength (BENCH1, round 1) | weak, honest | Elo ~1000-1460 vs Stockfish `UCI_LimitStrength`; 0/20 vs full Stockfish; puzzles 252/500 (91% under 1000, 9% above 2200) |
| Diagnosis | measured | the round-1 engine was a classical alpha-beta search (being moved to `tests/oracle/` as a sparring partner in BENCH1-R2); a one-look screen shows the current phase field sees worse than material (top-4 recall 20-49% vs 50-66%). The next round builds a one-look "eye" from the full OP1 operator on the attack digraph and listens along geodesics (at most 4 rays) instead of searching a tree; see `ONBOARDING.md` §6 |

## 9. What is explicitly not claimed

No universal solver, no polynomial passage for NP-hard classes, no superiority over state-of-the-art chess/Go engines,
no causal claim from circulation, no compression claim for the Queen's Dictionary. Each refusal is recorded with its
numbers in `docs/ideas/LEDGER.md`; each unfinished idea is parked with kernel, bridge and admitting test in
`docs/ideas/PARKED.md`.

## Reproduce

```bash
make pha-test                                                     # full suite in the Linux image (Docker)
python3 -m venv .venv && .venv/bin/pip install -e '.[test,notebook]'  # or on the host (Python 3.11, cargo >= 1.87)
make svd-build PYTHON=.venv/bin/python
.venv/bin/python -m pytest -q
```
