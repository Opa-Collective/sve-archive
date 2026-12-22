# PROMPTS.md

## Verified Executable Knowledge — Guided LLM Exploration

Attach the full synthesis preprint and, when useful, the source preprints on ANT v4.5/v5.0, model/graph digestion, verified smart digestion, `.antcolony`, CANTGBoost v19, and ANT–ADAM.

The prompts below are arranged in **four groups of three** with increasing depth. **Prompt 0** is a personalized entry point.

### Common instruction for every prompt

Treat the supplied preprints and artifacts as the primary research corpus. Always distinguish:

- exact mathematics from experiment;
- implementation from architecture proposal;
- controlled synthetic evidence from real-data evidence;
- self-reported implementation evidence from external replication;
- accepted ideas from rejected/replaced ideas;
- source-derived claims from new inference;
- positive results from negative results and explicit falsifiers.

Do not upgrade a metaphor into an algorithm, an implementation into a validated scientific claim, or a controlled result into universal superiority.

---

# Prompt 0 — Personal Research Navigator

I am exploring the S.V.E. programme summarized in **Verified Executable Knowledge**.

My background:
**[WRITE HERE]**

My main interests:
**[WRITE HERE]**

What I may want to build / test / compare / understand:
**[WRITE HERE]**

Preferred depth:
**[executive / engineering / mathematical / ML research / safety / systems / hardware / scientific]**

Please:

1. identify the parts of the synthesis most relevant to me;
2. explain the minimum vocabulary I need first;
3. separate implemented mechanisms, validated controls, architecture hypotheses, rejected ideas, and new proposed extensions;
4. recommend the shortest useful reading path through the paper;
5. identify the strongest negative result I should understand before becoming enthusiastic;
6. suggest three follow-up questions tailored to my interests;
7. propose one small falsifiable experiment I could realistically perform.

Do not merely summarize the preprint. Build a research route for me.

---

# Group I — Understanding the Full Architecture

## Prompt 1 — Reconstruct the entire S.V.E. stack

Explain the full synthesis as one architecture, beginning with

`g = exp(lambda) u`

and following information through:

**measurement → shared field → candidate detection → causal intervention → atomic bite → verification → law + residual → `.antcolony` → CANT evidence gate → selective deployment / abstention / rollback → CANTGit lineage → possible native hardware execution.**

For every stage state:

- the object being manipulated;
- the evidence required;
- the major failure mode being prevented;
- whether the stage is analytic, implemented, experimentally demonstrated, or proposed.

End with one compact dependency graph and a one-sentence definition of **Verified Executable Knowledge**.

## Prompt 2 — Rebuild the load-bearing mathematics

Extract the smallest set of equations and formal contracts that genuinely carry the architecture.

At minimum include:

- angular/log-norm decomposition;
- shared-field conservation and one-reality/two-timescales;
- tangent-bundle route memory;
- Queen generator banks and ordered genomes;
- noncommutativity / order preservation;
- functional-organ graph and atomic multi-site bite;
- law + residual decomposition;
- verification-constrained MDL / rate–distortion;
- CANT selective action and uncertainty gates;
- rotation–scale–residual hardware lowering.

For each equation or contract say:

1. what it guarantees;
2. what it does **not** guarantee;
3. what empirical test could falsify its practical usefulness.

Avoid decorative mathematics.

## Prompt 3 — Build the complete idea genealogy

Use the paper’s **74-section ANT integration atlas**, the standalone source index, and the CANTGBoost hypothesis registry to reconstruct the programme’s evolution:

**coordinate proposal → transport ontology → shared-field colony → route/program memory → whole-object digestion → verification-first runtime → living-colony search → constitutional immunity → semantic trajectories → executable memory → evidence-gated action → provenance/federation → hardware hypothesis.**

For every major transition explain:

- what problem forced the transition;
- what earlier claim was weakened, rejected, or replaced;
- what new falsifier became possible;
- what remains unresolved.

End with a table: **Idea / Survived? / Replaced by / Evidence / Next falsifier**.

---

# Group II — Adversarial Verification

## Prompt 4 — Audit every major empirical claim

Create a scientific evidence ledger covering:

- shared-field ANT;
- manifold recovery;
- Fourier/phasor/native-geometry codecs;
- shared charts and activation-SPD digestion;
- tangent routes;
- Queen codebooks;
- graph digestion;
- named-shock repair;
- whole-organism Digits;
- shared-Queen runtime;
- `.antcolony` replay;
- living-colony search;
- constitutional / invariant-auditor controls;
- semantic Ariadne labyrinth;
- incremental semantic memory;
- CANTGBoost v19 mechanisms;
- current Hugging Face real-data results;
- ANT–ADAM.

Use columns:

**Claim | Evidence class | Dataset/control | Metric | Positive result | Negative result/boundary | External replication? | Decisive next falsifier**.

The goal is to determine exactly which claims are safe to repeat in a scientific paper today.

## Prompt 5 — Study the Decoy Trap as a general theorem candidate

Analyze why a component can be highly salient yet functionally unnecessary, while a quiet component can be rare but causally critical.

Use the Digits rare-organ / cancelling-decoy experiment as the anchor, then generalize the pattern to:

- pruning;
- quantization;
- feature attribution;
- mechanistic interpretability;
- graph bottlenecks;
- retrieval;
- model editing;
- safety monitoring;
- multimodal fusion.

Formulate a possible **Decoy Trap principle** precisely enough to be falsifiable. Then propose at least four benchmark families in which local salience and causal necessity are deliberately separated.

## Prompt 6 — Try to destroy the programme

Act as a hostile but technically fair reviewer.

Attack the central engineering thesis:

> **When reusable structure is real, a verified executable law plus explicit residuals can improve the quality–bytes–latency–energy frontier without silently discarding function.**

Test it against:

- no reusable law exists;
- learned Queen discovery is ill-conditioned;
- metadata/residual cost erases compression;
- Sentinel coverage misses rare functions;
- holdouts are adaptively overfit;
- verification cost dominates savings;
- direct INT4/INT8 always wins;
- teacher-unloaded replay is fragile;
- CNIR/fused kernels fail to beat BLAS/vendor kernels;
- energy/ADC/programming costs erase hardware gains;
- semantic merge cannot be validated;
- the whole framework works only on planted structure.

For each, give a decisive experiment and the weaker claim that would survive a failure.

End with:

- the **minimum evidence that keeps the programme scientifically alive**;
- the **result that would falsify its central engineering thesis**.

---

# Group III — Implementation and Scale

## Prompt 7 — Design the decisive 100–300M model experiment

Design the next public-model experiment exactly as if you were writing its preregistration.

Require:

- dense, INT8, INT4, SVD/low-rank, and mixed-codec baselines;
- linked Q/K, V/O, gated-MLP and cross-layer organs;
- bounded activation reservoirs across domains and positions;
- cheap candidate detectors with measured recall budget;
- intervention-based selection;
- rare, OOD, adversarial and counterfactual Sentinels;
- global bytes/latency budget rather than uniform ranks;
- direct/high-precision repair crumbs;
- real `.antcolony` serialization;
- teacher deletion before final replay;
- file bytes, resident memory, load time, throughput, single-token/batch latency, and energy proxy;
- statistical uncertainty and seed-level results;
- early-stop criteria.

Specify the exact pass condition required before moving to 0.5B, 1.5B, and 3B models.

## Prompt 8 — Design CNIR and the fused runtime

The synthesis proposes a **Colony-Native Intermediate Representation (CNIR)** because the generic interpreter can be slower than BLAS.

Design CNIR v0.1 with typed operators for:

- Queen lookup;
- ordered Lie/Givens words;
- diagonal/radial scale;
- low-rank factors;
- direct INT8/INT4 fallback;
- sparse residuals;
- route gates;
- Sentinel barriers;
- commit/rollback points;
- provenance-compatible kernels.

Then define lowering to:

- CPU SIMD;
- Apple Metal/MPS;
- CUDA/Triton;
- future photonic/crossbar targets.

Specify a benchmark that decomposes runtime into **representation advantage, memory traffic, kernel quality, dispatch overhead, residual cost, and verification overhead**.

## Prompt 9 — Turn `.antcolony` + CANTGit into a federated standard

Design a realistic v1 standard for typed executable memory and content-addressed history.

Cover:

- canonical schema and numeric encoding;
- safe payloads;
- operator registry;
- signatures / trust policies;
- allocation and recursion limits;
- malicious-archive fuzzing;
- `.antdelta` and deterministic compaction;
- three-way merge;
- rollback and revocation;
- Safetensors payload interoperability;
- ONNX lowering;
- GGUF export;
- Hugging Face remote support;
- semantic codebook alignment between two colonies;
- unresolved-conflict quarantine;
- privacy-preserving federation;
- conformance tests across two independent runtimes.

Answer: **What must two runtimes agree on before `.antcolony` can reasonably be called a standard rather than a research format?**

---

# Group IV — Research Frontier

## Prompt 10 — Verification economics, Sentinel Goodhart, and adaptive audit

Develop the synthesis proposals on **Epistemic ROI / Value of Information** and **Sentinel Goodhart**.

Formulate a sequential decision policy balancing:

`Expected Loss of Wrong Commit`  vs.  `Cost of Verification`.

Include:

- mandatory catastrophic-risk checks;
- optional tests selected by expected value of information;
- holdout depletion;
- cross-fitting;
- reusable holdouts;
- rotating/procedurally generated Sentinels;
- cryptographically committed challenge sets;
- third-party blinded audits;
- privacy-preserving feedback;
- stopping rules.

Show how this changes the Verification Ladder from a fixed staircase into a budgeted epistemic controller without turning safety into a purely financial objective.

## Prompt 11 — Liquid Queen, dynamic memory, and semantic federation

Develop a theory of **Liquid Queen codebooks** under distribution shift.

A generator can be:

**active / dormant / probationary / retired**.

Define rules for:

- generator birth from persistent residual;
- promotion through repeated Sentinel success;
- decay and dormancy;
- reactivation after named shift;
- codebook version binding;
- migration compatibility;
- parent-bound deltas;
- CANTGit lineage;
- merging two colonies with partially overlapping generator vocabularies.

Propose a causal alignment method between `Q_A` and `Q_B` and define conditions under which two colonies should **refuse to merge**.

## Prompt 12 — Design the strongest next paper

Using the full synthesis, propose the single strongest follow-up paper that connects the largest number of currently separate ideas with the fewest new assumptions.

It must include:

- title and abstract;
- one central falsifiable hypothesis;
- minimal mathematical formalization;
- one decisive real-model experiment;
- strong low-bit and dense baselines;
- negative controls;
- hidden/dynamic Sentinel protection;
- teacher-unloaded `.antcolony` artifact;
- CANTGit provenance;
- CNIR/fused runtime measurements;
- energy-aware MDL;
- independent replication package;
- explicit failure criteria;
- figures/tables that communicate the result with minimal prose.

Also identify:

1. one attractive direction that should be **deferred** because current evidence is too weak;
2. one negative result that would still make the paper scientifically valuable;
3. a staged roadmap: **software falsification → external replication → hardware co-design**.

The answer should be a realistic research plan, not a manifesto.
