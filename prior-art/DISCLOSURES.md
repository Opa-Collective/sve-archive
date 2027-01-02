# What is disclosed

Sections 2, 4, 5, 6 and 7 repeat the disclosure texts of the packages word for word, apart from removed file links. Each package also holds the status of every claim, its limits, the conditions that would refute it, and known related work.

No exhaustive novelty search was made, and no claim to be first is made. Nothing was built or measured. Paths refer to the folder `SVE-prior-art`, which the archive parts form when unpacked.

**Search terms:** Mach-Zehnder interferometer mesh, optical matrix multiplication, photonic neural network, analog in-memory computing, processing using DRAM, Freivalds check, instance calibration passport, hardware-aware training, Clifford algebra Cl(8,1), geometric algebra accelerator, rotor weight format, balanced heater program, per-detector gain, Byzantine fault tolerant home cluster, erasure coding, threshold logic, peg board computer, processor-free classifier, 3D-printed optics, microwave matrix multiplier, piezo phase shifter.

## 1. Early ADAM preprints, 2026

Folder `01_adam-preprints-2026`

- **G01 ADAM-TPU / ADAM-PentaD (QNexus)**, [10.5281/zenodo.20433697](https://doi.org/10.5281/zenodo.20433697), first published 2026-05-28. Concept of a complex-spectral, rotation-native accelerator for language models: photonic interferometer meshes carry out rotations, analog crossbars carry out scaling, and a compiler maps the model through Clifford algebra. Add-ons of v0.5555 cover the 3+1 architecture, Kalman tracking, Krylov methods on the mesh, residue and finite-field checks, and non-volatile state anchoring. The author marks it as a research hypothesis.
- **G02 ANT-ADAM**, [10.5281/zenodo.21676926](https://doi.org/10.5281/zenodo.21676926), published 2026-07-29. Learning signals travel as packets with direction, log-scale, source and lifetime, and run on the ADAM substrate under a verification plane. Includes a typed executable memory format (`.antcolony`), simulations and falsification criteria.

## 2. Tabletop light multiplier and cartridge standard

Folder `02_homelab-mzi`, text of v1.1.1-r3

Multiply a non-negative number x ∈ [0, 1] by a signed weight w ∈ [−1, 1] with light, on a bench that one person can make from a consumer 3D printer, a floor tile and hobby electronics, and state by calculation when a mesh of such elements stops being accurate enough to be useful. The hard part is not the optics formula but phase stability: with 80 mm PETG arms, a 0.02 K difference between the arms already shifts the phase by about 106°.

1. **Optical path.** A 650 nm class 2 module enters a 15 mm non-polarising 50:50 cube BS1. Two equal 80 mm × 80 mm arms go over mirrors M1 and M2 to a second cube BS2. BS2 feeds two BPW34 photodiodes, D₊ and D₋. The beam runs 36 mm above the base.
2. **Printed bench on porcelain.** One PETG base, 213 × 188 × 56 mm, is bonded with three spots of silicone to a 300 × 300 × 9 mm porcelain tile. The tile gives flatness and mass; the print gives only position. M1 and BS2 sit on printed three-point kinematic plates, each with three M3 × 25 screws, captive nuts and springs at an 8 mm gap. No part needs print supports. An opaque lid blocks draughts and stray light, and its switch cuts laser power.
3. **Phase shifter.** M2 (12 × 12 × 2 mm) is glued to the centre of a 27 mm piezo buzzer that is held at its rim. At 45° incidence, mirror travel d gives a path change √2·d, so the full weight range 0…π needs 230 nm.
4. **Encoding.** x is the PWM duty of the laser, not its current, to limit wavelength shift. w is the DAC code of the piezo driver (0–21.8 V).
5. **Self-referenced weight readout.** c = (D₊ − k·D₋)/(D₊ + k·D₋) = V·cos φ does not depend on x or on laser power; k balances the two channels. The controller uses c to set and hold the weight.
6. **Calibration cycle** (hw/main.py). Dark level → full piezo cycle to erase hysteresis memory → rising sweep → k, V and a table cos φ → code. Before each new weight: full cycle, table value, then three corrections from the measured c. While the weight is held: one correction about every 100 ms, and a new sweep every 60 s.
7. **Calculation stack** (sim/mzi_sim.py). One MZI, triangular meshes with phase error, neighbour crosstalk, insertion loss and finite extinction, a Prandtl–Ishlinskii piezo, cold-start calibration, and the same task in INT4 and INT8.

#### Modular system (v1.1.0)

8. **Three layers** (MODULAR_SPEC.md). A host (ESP32, RISC-V or FPGA) drives an exchangeable analog cartridge over a Pmod-style 2×6 header and a keyed 2×5 header for power, calibration trigger, lid status, analog monitor and identity. The same connector serves the optical bench, a 2.1 GHz board and a future chip.
9. **Instance passport.** `calibration_profile.json` holds the loss and phase offset of every element, plus drift, noise, crosstalk and extinction of that unit. A 1-Wire memory on the cartridge holds the SHA-256 of the file, so the host refuses settings made for another unit.
10. **Fitting the model to the unit** (sim/hw_aware.py). Phases and singular values are refitted by least squares through the passport model, then the digital output layer is retrained on noisy outputs of that unit. Digital rivals get the same retraining.
11. **2.1 GHz cartridge** (rf_pcb/). Two MZIs from branch-line hybrids, four push-pull pairs of 8-bit phase shifters, step attenuators for singular values, and signed readout by hybrids against a reference, as with D₊ and D₋.
12. **Chip cartridge** (silicon/). Parametric MZI with heaters in both arms, triangular meshes, FDTD coupler length, and a carrier board of the same standard. Simulation only, without foundry verification.

#### Variants disclosed, not built and not calculated unless stated

- Substrate: granite, glass, Invar or concrete instead of porcelain. Print: PLA, ASA, resin or filled filament.
- Phase: stack piezo, voice coil, heated arm, liquid-crystal cell or a tilted glass plate instead of the buzzer.
- One physical MZI time-multiplexed over all entries of a matrix, with sums formed by charge integration or in software (sums in software are calculated here, in the digits test).
- Dither of the phase with synchronous detection instead of stepwise correction; a separate reference beam or detector for drift.
- Several benches on one tile with a shared laser and a shared lid.

- Coupler B = [[1, i], [i, 1]]/√2, element U(φ) = B·diag(e^{iφ}, 1)·B
- D± = x(1 ± V·cos φ)/2, φ = arccos w, **w·x = (D₊ − D₋)/V**
- Matrix M = U·S·Vᴴ; U and V are each a triangular mesh of N(N−1)/2 elements (Reck et al.)
- Phase error per element: σ² = drift²·T/2 + (noise/V)²/n + (π/(2ᵇ − 1))²/12, with calibration period T and n samples per zero correction
- Extinction from coupler error δ: ER = 1/sin²(2δ)
- Crosstalk: φₖ → φₖ + κ·Σ φⱼ over the neighbouring elements
- Thermal phase: 2π·2L·α·ΔT/λ, with L = 80 mm and α = 60·10⁻⁶ 1/K

The optics **applies** a matrix. It does not **solve** for one. The SVD, the mesh decomposition, the calibration tables and any training run on an ordinary computer; light only carries out rotations that were already found. The O(N³) cost of the decomposition stays digital and must be paid again whenever the matrix changes. So a fair comparison counts decomposition and phase loading, and this disclosure claims no optical speed-up of SVD, matrix inversion or training. The inverse checked in the tests is also computed digitally and then applied.

## 3. Home computer 2.0

Folder `03_home-computer/v2.0-draft`

This package had no disclosure text of its own. The summary below was written on 2027-01-02 from its code and `expected_output.txt`.

1. **Computer without a main unit ("colony").** The same small program runs on any machine with Python. Files are addressed by content hash and split with a Cauchy-matrix erasure code over GF(256), so any k of n parts restore the file; missing parts are rebuilt on the living nodes. Requests are signed with a shared key. Shared work is cut into pieces and two nodes check each piece. Run as six processes on one PC, with three killed during the work.
2. **Table as keyboard.** Four piezo discs at the corners of a table top record the bending waves of a tap, and the spectrum tells which of 12 zones was touched. The table is trained again with objects moved around, so that later changes matter less. Calculated: 99.5 % correct after ten training rounds, 88.2 % with one disc.
3. **"Eye" cartridge without multi-bit converters.** Sixteen photodiodes, weights as resistors, and comparators that give the answer as single bits. Resistor values are chosen from the measured gains of that one unit (its passport). Calculated on 4×4 digits: 95.9 % with the passport against 91.0 % without for four classes.
4. **Resistor network that learns in place.** Each edge changes its conductance from its own voltage in a free and a nudged state (coupled learning), which absorbs ±20 % parts and two swapped wires. Calculated median error: 0.5 % after learning against 6.3 % when built to the drawing.
5. **Glitter seal as identity.** A drop of varnish with glitter is photographed under a lamp and compared with the stored picture, to recognise one's own unit. It is not a secret key: a forger with 0.1 mm precision passes too often.

**Checked and rejected in the same package:** speckle as a secret key (a learning attacker predicts it with correlation 0.997), an oscillator Ising machine (slower than annealing on an ESP32 up to 64 nodes), removing converters by one wave with three readouts (linear layers collapse into one), and the computer as a heater (a chip using a third of the energy saves more).

## 4. Prototype v3.0: a cluster that does not trust its nodes

Folder `04_home-prototype/v3.0`

1. **Home cluster of analog cartridges that does not trust its nodes.** Each node holds a matrix cartridge with its own passport. The owner accepts an answer Y for inputs X and weights W only if `Y·r ≈ X·(Wᵀr)` for a secret random r, with a threshold taken from the calibrated noise of healthy units. The coordinate-wise median of the accepted answers is the result; with none accepted the result is `UNKNOWN`.
2. **Attestation before every task.** `psi = H_actual ^ H_spec` over code, weights and passport, computed from the same bytes that are then used. Mismatch: the node refuses to compute and says `UNKNOWN`, but still serves stored files. Every node has its own key and a pair key with each peer; answers are signed over a one-time number.
3. **Two houses and a witness.** Files are content-addressed and erasure-coded, always into as many parts as there are nodes, so a file written during a split spreads afterwards. The one mutable pointer uses a majority register with a seventh small witness in a third place.
4. **Calibration triggered by the check.** The same residual on working data decides when a drifting or bumped cartridge is recalibrated.
5. **Classifier without a processor ("Abacus").** 64-12-10 network from 27 DIP chips. Flash addressed by (step, activation) returns the finished 16-bit product, and in the second layer the product with tanh already applied. A counter, an adder, a register and a comparator do the rest. The winning score is shown on LEDs as a self-test signature.
6. **Copper matrix.** A passive 2.1 GHz 2×2 multiplier: four branch-line hybrids, weights set by line length, the singular-value ratio by one resistive pad. Board permittivity error is compensated by shifting the measuring frequency.
7. **Record format** in which synthetic data cannot pass as measured, and a noise and drift estimate that fills the passport.

Variants, not built and not calculated: witness as a microcontroller, phone or rented server; several residuals per batch; weights in mask ROM, diode matrix or punched card instead of flash; copper matrix with exchangeable line sections; Abacus reading the 16-photodiode "Eye" through its input header.

## 5. Prototype v3.30: the peg chip

Folder `04_home-prototype/v3.30`

1. **Peg chip.** A board with one 4×4 square of three-pin sockets per class, laid out like the picture itself. A peg connects the row resistor to the cell line (weight +1), to its complement (−1), or is absent (0). A fixed divider on each row keeps rows with different numbers of pegs comparable. Emitter-coupled transistors light the lamp of the highest row; near-equal rows light two lamps, read as "unknown".
2. **Learning by hand.** Empty square: set the pegs to the picture. Wrong lamp or two lamps: in the right square every peg moves one step towards the picture (opposite, absent, matching), in the brightest wrong square one step away.
3. **The same board as logic.** Two rows with opposite pegs and a comparator form a threshold gate. One board is a full adder: carry = a + b + c, sum = a + b + c − 2·carry. Boards chain by cable. NAND and a set-reset latch use one pair each.
4. **Abacus in eight blocks**, split along the existing netlist.
5. **Pre-vote for the seven-node register.** A house without a majority polls first and does not raise the ballot number, so it cannot block the house that has one.
6. **Wordless instructions**, including a lamp test for every wire.

Variants, not built and not calculated: pegs as wooden or magnetic plugs, coloured pegs for several weights, light sensors instead of switches, larger squares, more classes, boards as wall panels or furniture parts.

## 6. ADAM v1.0 and v2.0

Folder `05_adam-machine/adam-v1.0`

### ADAM v1.0

1. **Verified processing-using-DRAM.** Matrix-vector products computed inside commodity DRAM by multi-row activation are
   accepted only after an exact block check `Σ_{i∈b} r_i y_i ≡ (W_bᵀ r_b) · x (mod p)` on a trusted host, with `r` kept off
   the module. A failed block is recomputed by the host.
2. **Passport written by the check.** The host's recomputation of a failed block shows which column lied; that column is moved
   to a spare column and recorded in the instance passport (`adam-passport/1`). Screening is therefore continuous and driven
   by production traffic, not only by a one-time calibration run. Columns that start lying later are caught the same way.
3. **Pushing hardware past its margin under the check.** Because every answer is checked and lying columns are replaced,
   a module may be run with more breaking columns (lower voltage, shorter timing, worse parts) than screening alone allows.
   In the emulator, 10 % breaking columns still give exact results at 2.2 % host work. The speed or energy gained by doing so is not calculated.
4. **Signed-digit input through the complement track.** The input is encoded in non-adjacent form; a digit −1 selects the
   complement row that the dual-track layout already stores (`−b = ¬b − 1`), with one host constant per product, so no offset
   and no extra rows are needed.
5. **One carry-save tree over all input digit levels.** Each selected row enters the tree at its digit level, so one number
   per column is read back instead of one per input bit.
6. **Rotation folded into weights for PUD.** Block Hadamard with random signs on the input side, merged into the stored weights,
   before integer quantisation for in-DRAM computation.
7. **Additive heterogeneous machine.** Layers are split between the CPU path (reads weights over the bus) and ADAM-Mem modules on
   their own controller (uses internal bandwidth), so their throughputs add; both are checked by the same host.
8. **One architecture for language and machine.** ADAM-the-language's split between search and checker (F09 §3) applied to
   hardware: substrates are search components, the host is the checker, the passport is the receipt log, `UNKNOWN` is a legal answer.
   Residual certificates extend the rule to SVD (`certify_svd`) and other solves from Phase Algebra.

Variants, not built and not calculated: the same check on rented or neighbour GPUs with a fresh `r` per request; ADAM-Mem on
DDR3 or HBM2; block size chosen by the passport; several `r` per product for a lower miss rate; the check on an FPGA next to
the modules; ADAM-Mem as the draft model of speculative decoding while the CPU verifies; the Eye cartridge feeding ADAM-Mem directly.

### ADAM v2.0

Folder `05_adam-machine/adam-v2.0`

1. **One field, many readers.** A linear optical computation whose output field is read by several readers at once, each taking
   the projection it needs: converters for the next nonlinearity; a Freivalds check `Σ rᵢyᵢ` against `sᵀx` with `s = W_effᵀ r`;
   the intensity as a picture; the static error pattern as an instance identity. No reader receives a converted copy made for
   another.
2. **Check against the passport, not the ideal.** The check vector `s` is computed from the measured effective matrix of the
   calibrated mesh, so static fabrication error does not hide new drift; the residual of each check group is a continuous health
   signal, and a failed group triggers host recomputation and re-tuning of that layer only.
3. **Rotor format as the native weight format of meshes.** Every matrix is trained as `W = L·P·R` with block-diagonal `R`, `L` and a
   fixed shuffle `P`; on light it is two rows of small MZI meshes with a passive waveguide crossing between them and one readout;
   on DRAM it is two block products; the same check covers both. Small meshes bound the error growth and the yield loss.
4. **Chip-bound phase program.** The static angle error of every MZI is measured and subtracted in the phase program. The program
   makes its own chip as precise as an ideal one and makes any other chip worse than uncompensated, so the program file is bound
   to the chip and doubles as identity and copy protection.
5. **Spares for meshes.** Check groups that keep failing after re-tuning move their block to a spare mesh, recorded in the passport
   as in v1.0 for DRAM columns.
6. **Incremental KV-cache certificate.** For attention over a growing cache the host keeps `s = Σ r_j k_j` and `w_j = ρ·v_j`,
   updated in O(d) per new token, and checks scores `Σ r_j y_j = s·q` and outputs `ρ·out = Σ a_j w_j` in O(T + d), for any
   executor of attention.
7. **Gated on-device learning.** Only LayerNorms and the `L` factors learn, with replay of old data, as a separate delta. A delta is
   accepted only if it lowers loss on held-out own data, does not raise loss on a canary set, and does not shrink the
   "lie minus truth" margin of listed author statements. Proposals whose text is dominated by long repeated n-grams go to
   QUARANTINE. The same gate applies to deltas received from other nodes.
8. **Sparse checking under slow drift.** Checking one token in N bounds detection delay at about N tokens at 1/N of the cost, as
   an explicit mode next to exact checking.

Variants, not built: the check detector as an optical tap with a fixed ±1 mask in front of one photodiode; digital tags for the
token and layer in the time envelope of the same pulses; averaging two chips with independent errors; device noise as sampling
temperature in a separate non-audited mode (G01 §8.4); the pixel reader on the 16-photodiode Eye of v3.30.

## 7. ADAM-Chip 3.0, v4.0 and v4.4

Folders `adam-chip-3.0`, `adam-v4.0` and `adam-v4.4` in `05_adam-machine`. Items 1 to 11 come from ADAM-Chip 3.0, 12 to 18 were added in v4.0, and 19 to 28 in v4.4.

1. **Cl(8,1) carrier as a coherent wave.** A multivector of Cl(8,1) (512 real coefficients) is carried as a 16×16 complex
   amplitude array, e.g. 16 spatial modes × 16 wavelengths, using the isomorphism Cl(8,1) ≅ M₁₆(ℂ) given by nine
   anticommuting 16×16 matrices (eight Hermitian, one multiplied by i). A geometric product A·X is one pass of a 16-mode
   linear optical network applied to all wavelength channels at once; encoding and decoding are scatter operations because
   every basis blade maps to a phased permutation matrix with entries in {±1, ±i}.
2. **Central pseudoscalar as global optical phase.** The central blade I₉ (I₉² = −1) is represented by i·𝟙. The "clock"
   cos θ + I₉ sin θ is the global phase of the wave; it is treated as free (no hardware, no calibration) and as the place where
   uniform thermal drift is absorbed.
3. **Thermal design rule "flat, not cold".** Equal-path meshes (e.g. Clements) are used so that uniform temperature change is a
   global phase (invisible to intensity readout and to sandwich products). Cooling and heater placement aim at a flat
   temperature field rather than a low one; spatial gradients are the only error source and are monitored.
4. **Cut-free heater law.** Phase corrections are computed next to the target phase (unwrapped around it), so the 2π cut of the
   heater law never lies near an operating point; closed-loop correction then converges exactly instead of oscillating.
5. **Balanced constant-power phase program.** Each MZI phase is written as linear push-pull around a constant bias, so the heater
   power of every MZI, and of the chip, is the same for every program. The crosstalk error then is a fixed affine function of
   the program; it is measured once (probing n² + 1 programs for an n-mode mesh) and every later program is pre-compensated by
   one linear solve, with no measurement per program and no thermal transient on reprogramming. Push-pull without bias is used
   when programs change rarely (half the power, needs a loop).
6. **Smooth load ramps tied to the supply resonance.** Power-up of compute tiles is ramped over at least one LC period of the
   power-delivery network; the schedule is part of the passport.
7. **Wing-aware engines.** The left wing Cl(4,1) (e₋, l₁, l₂, l₃, a) ≅ M₄(ℂ) is mapped to a phase engine; the right wing Cl(5,0)
   (a, r₁, r₂, r₃, e₊), whose pseudoscalar squares to +1 and is central in the wing, splits the 16 modes into two 8-mode halves
   by the projectors (1 ± I_R)/2, and right-wing operations run on two independent 8-mode meshes. The shared axis a is one bus.
8. **Two-sided layers.** A neural layer is Y = Σₕ Aₕ·X·Bₕ with Aₕ, Bₕ ∈ Cl(8,1) (1 024 real parameters per head), i.e. a
   Kronecker-tied version of the rotor format W = L·P·R of ADAM v2.0. Left action runs on the mode mesh, right action after a
   mode↔wavelength transpose built from AWGR cyclic routing and (de)multiplexers, or after a digital transpose.
9. **Exact digital Cl(8,1) unit.** Blade products as 9-bit XOR plus a parity sign circuit; exact nilpotent transports
   (1 + tN)⁻¹ = 1 − tN with N = (a + e₋)lᵢ for rollback without a history buffer; rational Cayley rotors (1 − t² + 2tB)/(1 + t²)
   with B² = −1, exact in integer arithmetic, used to write and to verify phase programs.
10. **Freivalds check of Clifford products in the M₁₆(ℂ) form** (C r = A(B r)), feeding the passport and the fail-stop
    attestation of ADAM v1.0/v2.0.
11. **Honest cost model.** Throughput and energy per token are computed with weight streaming, reprogramming time, static heater
    power and the memory wall included, against public GPU specifications, with best / mid / worst assumptions.

12. **Loss-depth budget.** The optical path of a tile is capped (≈ 12 dB) because laser energy grows as 10^(loss/10); the
    16-mode carrier is then realised as two 8-mode meshes split by the right-wing projectors or as a Kronecker 4 ⊗ 4 layout
    (block meshes, fixed crossing, block meshes), depth 8 instead of 16.
13. **Check residual as thermometer.** The check residual of a calibrated mesh is used as a measurement of the temperature
    gradient across the mesh (linear for small gradients, blind to uniform heat), with no extra sensor; it drives heater trim
    and the G4 balance.
14. **Two-sided Cl(8,1) layers as a parameter-efficient model format on any hardware** (CPU, GPU, DRAM-PUD, wave), with the
    same weights usable on a wave tile; measured on a character LM at equal weight count (see §2).
15. **ENOB-aware readout.** Layers are read at the effective bits real converters deliver (≈ 6.4 for 8-bit 10 GS/s), with a
    deferred read of two-sided products (one conversion per A·X·B instead of two).
16. **Reversible training with exact Cayley rotors and nilpotent transports**, so activations need not be stored for the
    backward pass (idea, not implemented).
17. **Tile-level witness and median** (from the v3.30 cluster) instead of discarding faulty tiles.
18. **Pre-registered experiments S1–S3** with success and failure criteria fixed in the hashed archive before they are run.

19. **Model-to-mesh compiler.** Each trained complex matrix of a two-sided Cl(8,1) layer is split by SVD into two unitary
    meshes (the "Alpha" and "Beta" cores of ADAM-PentaD) in Clements order plus a column of attenuators; batched closed-form
    nulling, 240 MZI per 16×16 matrix, rebuild error 2·10⁻¹⁵ (`chip/compiler.py`).
20. **Whole-model physical emulation.** A trained character LM (1536 matrices, 368,640 MZI) is run through the compiled meshes
    with quantised phase DACs, attenuator DACs, phase noise and ENOB-limited I/Q readout on every pass (`chip/physlm.py`).
21. **Hardware-aware distillation through the converter.** Fine-tuning with a straight-through quantiser at the chip's ENOB on
    every pass and multiplicative weight noise (`train/distill.py`).
22. **Wide instruction word (128 bit)** carrying host op, phase-program reference, rank, mode mask, wavelength count, source,
    destination and flags in one word; a Cl(8,1) layer is assembled as LOAD / PASS / READ / CHECK / TRANS / ACC, and every
    pass is checked against an enrolment passport s = Mᵀr (`chip/isa.py`).
23. **Digital Cl(8,1) core in RTL**: blade product as mask XOR plus sign parity (signature with e₀² = −1), 512 signed
    accumulators, Freivalds check modulo the Mersenne prime 2³¹−1 without a divider (`rtl/adam_core.v`, Amaranth source).
24. **Mesh layout rules as geometry**: idle guides of equal optical length, push-pull heaters on both arms, guard rows of
    dummy heaters, 1 % taps to monitor photodiodes used as the residual thermometer (`layout/*.gds`).
25. **Residue check with coprime moduli 31, 127, 251** (bit widths 5, 7, 8) replacing the non-existent CRT decomposition over
    GF(2⁵)×GF(2⁷)×GF(2⁸); exact integer range 988,187.
26. **Unitary on-chip plasticity**: Oja's subspace rule applied as a Cayley step on U(n), so learned weights stay programmable
    as phases; **Kalman tracking of drift** from the residual thermometer; **pilot-aided homodyne telemetry**; **Krylov power
    iteration on the mesh** for σ_max; **adaptive multilevel splitting** for rare-fault probabilities; **Gumbel-max token
    sampling from detector noise** (with health tests required on silicon); **measured boot** as a SHA-256 chain over firmware
    and phase programs (`chip/pentad.py`).
27. **Batch rule for time-multiplexed tiles**: batch ≈ reprogramming time / pass time (1, 51, 625, 3500 tokens for LNOI, BTO,
    MEMS, TiN phases at 1.6 ns per 16-vector pass); weights as non-volatile phases, heaters only for trim.
28. **Per-detector readout gain** (one AGC/TIA gain per photodiode, shared by the batch) instead of one gain per tensor:
    with 4 effective ADC bits the trained LM reads 2.840 bit/char instead of 3.297 (`chip/agc.py`).

## 8. Notes on faster certified matrix decomposition

File `06_numerics-notes/ENGINE-NOTES_2027-01-01.md` (Russian). These are hypotheses and planned tests, not results:

- reduce a dense matrix to a band with blocked reflections (versors) first, then finish with waves of rotations;
- obtain rank, noise floor and leading modes from a Lanczos chain started at an anchor vector, without the full decomposition;
- compute the bulk with a fast untrusted path and accept it only after refinement and an independent certificate;
- split the spectrum by commuting involutions `sign(A − μI)`, using multiplications only, which suits an interferometer mesh. A test on a CPU was 10 times slower than the standard library;
- use one 16×16 complex block, a single element of Cl(8,1), as the unit of work instead of 2×2 cells;
- search for one global rotation exp(Ω) instead of many small ones;
- reorder the axes (Fiedler or reverse Cuthill–McKee) and rotate only inside the resulting band.

## 9. Index of drawings and layouts

| Drawing | Where in the archive | Source files |
|---|---|---|
| Optical bench, full assembly | `02_homelab-mzi/v1.1.1-r3/cad/preview.png` | `mzi_assembly.step`, `mzi_print.3mf`, `stl/`, `partdown/` in the same folder |
| Wiring of the bench | `02_homelab-mzi/v1.1.1-r3/hw/SCHEMATIC.md` | `hw/main.py` (firmware) |
| Chip layouts: one MZI, 2×2 and 4×4 meshes | `02_homelab-mzi/v1.1.1-r3/silicon/mesh_4x4.png` | `*.gds`, `layout.py` |
| 2.1 GHz board, active version | `02_homelab-mzi/v1.1.1-r3/rf_pcb/` | `microstrip.py`, `geometry.csv`, `sparams.csv` |
| Home computer, wordless assembly | `03_home-computer/v2.0-draft/assembly.png` | `sheet.py` |
| "Abacus" classifier without a processor | `04_home-prototype/v3.0/v3/diy/kicad/abacus.png` | `abacus.kicad_sch`, `abacus.kicad_pcb`, `BOM.csv` |
| Host board for cartridges | `04_home-prototype/v3.0/v3/diy/kicad/host.png` | `host.kicad_sch`, `host.kicad_pcb` |
| Passive copper matrix, 2.1 GHz | `04_home-prototype/v3.0/v3/diy/kicad/rf_passive.png` | `rf_passive.kicad_sch`, `rf_passive.kicad_pcb` |
| Peg chip board | `04_home-prototype/v3.30/v3.30/kicad/peg_chip.png` | `peg_chip.kicad_sch`, `peg_chip.kicad_pcb` |
| Peg chip, wordless instructions | `04_home-prototype/v3.30/v3.30/results/instructions.pdf` | `peg/instructions.py` |
| ADAM test chip T2, 4 modes | `05_adam-machine/adam-v4.4/layout/adam_T2.svg` | `adam_T2.gds`, `layout.py` |
| ADAM tile, 16 modes, 120 MZI | `05_adam-machine/adam-v4.4/layout/adam_TILE16.svg` | `adam_TILE16.gds`, `layout.py` |
| ADAM digital core | `05_adam-machine/adam-v4.4/rtl/adam_core.v` | `rtl/adam_rtl.py` |

![ADAM test chip T2, 4 modes. Colours changed for readability](img/adam-t2-layout.webp)

*ADAM test chip T2, 4 modes. Colours changed for readability*

![4×4 interferometer mesh, layout](img/mzi-mesh-4x4.webp)

*4×4 interferometer mesh, layout*

![Home computer 2.0, wordless assembly](img/home-computer-assembly.webp)

*Home computer 2.0, wordless assembly*

![Abacus: classifier without a processor, circuit board](img/abacus-board.webp)

*Abacus: classifier without a processor, circuit board*

![Host board for cartridges](img/host-board.webp)

*Host board for cartridges*

![Passive copper matrix at 2.1 GHz](img/copper-matrix.webp)

*Passive copper matrix at 2.1 GHz*

![Peg chip, wordless instructions](img/peg-chip-instructions.webp)

*Peg chip, wordless instructions*
