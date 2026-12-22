# PROMPTS.md — Phase Algebra V: The Epistemic Engine

Use these prompts with **Phase Algebra V: The Epistemic Engine** and, where useful, its three primary source documents:

1. *Phase Algebra IV: Kernel*
2. *Phase Algebra: Applications, Open Problems, and Claims That Must Not Be Made*
3. *Bold Open Projects: Seventy-Two Audacities and One Open Horizon*

The prompts are grouped in sets of three and increase in depth. Treat the supplied manuscripts as the primary corpus. Always distinguish **exact mathematics**, **measured evidence**, **design-only mechanisms**, **new synthesis proposals**, and **speculative audacities**. Scriptural imagery is a disclosed source of questions, not empirical or mathematical proof.

---

# Prompt 0 — Personal Research Navigator

I am reading **Phase Algebra V: The Epistemic Engine**.

My background / field:
**[WRITE HERE]**

What interests me most:
**[WRITE HERE]**

What I might want to build, test, falsify, or apply:
**[WRITE HERE]**

Preferred depth:
**[overview / numerical / mathematical / systems / AI / hardware / research-level]**

Please act as a research navigator.

1. Identify the parts of the manuscript most relevant to my interests.
2. Separate what is already measured from what is only designed or proposed.
3. Give me the minimum mathematical vocabulary I need.
4. Recommend the shortest reading route through the paper.
5. Identify the strongest negative result or nonclaim I should understand before becoming enthusiastic.
6. Select three Audacities that best match my background and explain why.
7. Propose one experiment I could realistically perform, including its baseline and killer observation.

Do not merely summarize the paper; tailor the route to me.

---

# Group I — Understand the Kernel

## Prompt 1 — What survived the inspiration?

Reconstruct the Phase Algebra IV design process from **image → mathematical translation → correction → surviving object**.

Explain the role of:

- the centre of the Clifford algebra;
- unitalization / the polar step;
- the second opposite-sign dimension and hyperbolic rotors;
- listening by Rayleigh response rather than gradient descent;
- the golden-angle anti-resonance idea;
- the corrections forced by mathematics: no absorption, no `0 = 1` collapse, and no claim that permutation creates accuracy.

For every item label it as:

**motivation / exact identity / standard mathematics / measured result / design-only mechanism**.

End with a precise answer to: **What, if anything, depends scientifically on the scriptural source of the ideas?**

## Prompt 2 — Derive the load-bearing mathematics

Explain and derive the smallest set of equations needed to understand the Phase IV kernel:

- the Rayleigh-quotient second-order error;
- the `1+3+1` signature and null pair;
- elliptic versus hyperbolic rotors;
- the even/odd `Cl(2,0)` phasors;
- two-sided phase locking;
- `sigma_1 = rho_+ + rho_-` and `sigma_2 = |rho_+ - rho_-|`;
- the Frobenius and determinant invariants;
- null-cone degeneracy;
- why a global problem cannot be solved by independently locking every pair.

For every equation state:

1. what it guarantees;
2. what it does not guarantee;
3. whether it is exact, classical, measured, or unimplemented.

## Prompt 3 — Simulate the four beats on paper

Take a small matrix example and walk through the Phase IV four-beat design conceptually:

0. preparation / canonical ordering / tuning fork;
1. polar step;
2. spectral separation;
3. Wilkinson-shifted rotor tuning in commuting layers;
4. hyperbolic boost to singular values;
5. optional materialization of `U,V`.

Do not pretend the complete pipeline has been benchmarked.

Show where:

- spectrum-only execution can stop early;
- missing data changes amplitude;
- a heterogeneous family member is excluded because it lacks an axis;
- extended precision is required near cancellation;
- BLAS-3 layer materialization may replace pairwise BLAS-1 updates.

---

# Group II — Attack and Falsify It

## Prompt 4 — Reproduce the Open Problems queue

Treat the paper as a research manager.

Rank the open problems by **expected information gained per unit cost**:

- Wilkinson shift;
- layer as one GEMM;
- relative spectral-tail accuracy;
- block size / padding;
- structure detector;
- golden-layer resonance mechanism;
- energy-ratio damping;
- block-aggregated field;
- four-beat implementation;
- PGA motors;
- photonic closed loop;
- signed orientation.

For each give:

**hypothesis / baseline / decisive metric / killer / estimated engineering effort**.

Then tell me which three experiments should be run first and why.

## Prompt 5 — Enforce the eight “claims that must not be made”

Act as a hostile reviewer.

For each of the manuscript’s eight explicit nonclaims:

1. explain why the attractive statement is false or unsupported;
2. show the mathematical or empirical failure mode;
3. formulate the strongest weaker statement that *is* defensible;
4. propose a test that could someday justify promoting that weaker statement.

Pay special attention to:

- photonic JOIN;
- universal unitary accuracy;
- Jordan/defective matrices;
- compressing an orthogonal matrix by its own SVD;
- “Kalman” terminology;
- undoing non-orthogonal gains;
- algebraic absorption;
- query-plan gauge analogies.

## Prompt 6 — Try to kill the whole Phase IV programme

Assume you have six months and want to determine whether the Phase Algebra V research programme deserves continued work, beginning with the decisive tests inherited from the Phase Algebra IV Kernel.

Design the smallest adversarial benchmark suite covering:

- graded singular spectra;
- nearly defective / Jordan matrices;
- clustered spectra;
- random dense matrices;
- structured matrices where a specialist solver should win;
- missing observations;
- heterogeneous joint-diagonalization families;
- finite-precision and silent-error injection.

Compare against strong LAPACK/Jacobi/randomized baselines.

Define in advance:

- what would establish a narrow useful niche;
- what would reduce Phase Algebra to diagnostics only;
- what would kill the numerical-solver programme entirely.

---

# Group III — The 72 Audacities as a Research Operating System

## Prompt 7 — Find the audacities that actually belong together

Cluster all **72 Audacities + the Open Horizon** by shared technical dependency rather than by the nine editorial Frontiers.

Possible hidden dependency families include:

- rotor compiler / proof transcript;
- missingness and negative-space inference;
- ontology / semantic transport;
- rare-event evidence gates;
- analytic law discovery;
- hardware execution;
- open scientific memory.

For each cluster identify:

1. the smallest shared primitive;
2. which Audacity should be tested first;
3. which later Audacities become unnecessary if the first one fails;
4. the highest-leverage common artifact that should be built once.

Produce a dependency graph rather than a list.

## Prompt 8 — Pick one Audacity and make it publishable

I choose Audacity **[NUMBER / TITLE]**.

Turn it into a realistic research paper.

Include:

- exact research question;
- current reality anchor from the source;
- strongest baseline;
- minimal mathematical model;
- first decisive experiment;
- pre-registered killer;
- negative controls;
- reproducibility package;
- what result would still be valuable if the central hypothesis fails;
- title and abstract for the resulting paper.

Do not expand the claim beyond the Audacity’s original evidence tier.

## Prompt 9 — Turn the Open Horizon into an algorithm

Formalize the **Open Horizon** as a research-planning algorithm.

Input: an apparently impossible research question.

Output:

- dependency DAG;
- assumptions;
- known artifacts;
- missing bridges;
- cheapest experiment that eliminates the largest downstream branch;
- killer for every bridge;
- artifact manifest;
- stop / continue rule;
- negative-result lineage.

Define an objective such as expected information gain or expected eliminated hypothesis mass divided by experiment cost.

Then test the proposed planner on three example questions from the 72 Audacities and compare it with a naive “make a roadmap” approach.

---

# Group IV — Synergy, New Research, and the Long Horizon

## Prompt 10 — Connect Phase Algebra to S.V.E. without mixing evidence

Explain how Phase Algebra can interface with:

- ANT agents;
- Detection/Selection Firewall;
- Queen codebooks and ordered genomes;
- `.antcolony` executable memory;
- CANT evidence gating;
- CANTGit scientific lineage;
- ANT–ADAM rotation-native hardware.

For every mapping distinguish:

**exact structural correspondence / useful analogy / untested engineering proposal**.

Then design one end-to-end prototype:

**matrix or model → Phase passport → proposed rotor law → independent Sentinel verification → executable artifact → CPU/FPGA/MZI reader → replay + provenance**.

The goal is to prove interoperability, not philosophical unity.

## Prompt 11 — Evaluate the new synthesis hypotheses

Critically evaluate these proposed extensions from the synthesis paper:

- Wilkinson shift as a typed local recentering event;
- phase-locking attention;
- typed NULL / missingness rather than one universal null vector;
- blinded invariant Sentinels;
- subspace-coupled federated learning;
- temporal wedge / rotor trajectory memory;
- geometry-assisted entity blocking before exact JOIN;
- the “Clifford Minotaur” as a candidate Sentinel feature.

For each:

1. give the strongest plausible mechanism;
2. identify prior methods it could collapse into;
3. define the minimal decisive experiment;
4. define the killer;
5. rank it by scientific value if successful.

Reject beautiful ideas aggressively when the mechanism is not identifiable.

## Prompt 12 — Design the strongest next Phase Algebra paper

Using the complete synthesis, propose the single follow-up paper that would most increase the credibility of the entire Phase Algebra programme.

Constraints:

- it must test a real unresolved weakness, not add another metaphor;
- it must use strong classical baselines;
- it must include at least one negative control;
- it must publish raw artifacts and failures;
- it must contain a result that can kill a central branch;
- it should create an artifact reusable by several of the 72 Audacities.

Provide:

- title;
- abstract;
- hypotheses;
- methods;
- benchmark suite;
- figures/tables;
- pre-registered success and failure criteria;
- exact artifact bundle;
- a three-stage roadmap from **weekend experiment → independent replication → larger programme**.

Finally answer: **what should *not* be worked on yet, even if it is intellectually attractive?**
