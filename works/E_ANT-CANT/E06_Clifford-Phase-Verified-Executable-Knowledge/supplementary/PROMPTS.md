# PROMPTS.md

## Clifford-Phase Verified Executable Knowledge - Guided LLM Exploration

Use these prompts with **Clifford-Phase Verified Executable Knowledge** and, when available, the three source manuscripts from which it was constructed.

The prompts are organized into four groups of three. They move from orientation, through mathematical and epistemic audit, to implementation and ambitious research design.

### Common instruction for every prompt

Treat the supplied manuscripts as the **primary research corpus**. Keep the evidence classes separate:

- **[E] Exact** - theorem, identity, conservation statement, or exact algebra under stated assumptions.
- **[M] Measured** - result from a specified experiment or prototype.
- **[I] Implemented** - executable mechanism exists, but implementation alone is not validation.
- **[H] Hypothesis** - architecture/generalization awaiting decisive testing.
- **[P] Proposal** - cross-manuscript extension introduced for future research.

Do not promote a metaphor into an algorithm, an algorithm into a validated claim, or a synthetic result into universal superiority. In particular:

- phase coherence is not truth;
- bivector magnitude is not automatically new information;
- salience is not causal necessity;
- low rank is not dispensability;
- zero-padding missing axes is not neutral;
- continuous geometry does not replace exact relational JOIN semantics;
- a rotor schedule is not evidence of photonic speedup;
- an attested artifact is not automatically correct.

---

# Prompt 0 - Personal Research Navigator

I am reading a research programme that integrates **Clifford / geometric algebra, phase-resonance SVD, heterogeneous tabular geometry, ANT/CANT verified executable knowledge, and rotation-native hardware**.

My background:
**[WRITE HERE]**

My main interest:
**[WRITE HERE]**

What I might want to build, test, compare, or understand:
**[WRITE HERE]**

Preferred depth:
**[executive / mathematical / numerical-linear-algebra / ML / data engineering / database / systems / hardware / safety / research-level]**

Please act as my research navigator.

1. Identify the parts of the integrated preprint most relevant to me.
2. Give me the minimum conceptual vocabulary I need before reading them.
3. Separate exact mathematics, measured results, implementations, hypotheses, and proposals.
4. Recommend the shortest useful reading order through the paper.
5. Tell me the strongest negative result or limitation I should understand before becoming enthusiastic.
6. Suggest three follow-up questions tailored to my interests.
7. Propose one small, falsifiable experiment I could realistically perform.
8. If my interests overlap with the ANT/CANT stack, explain precisely where the Clifford/phase layer would enter the Detection/Selection/Verification pipeline.

Do not merely summarize the document. Build a research route for me.

---

# Group I - Understanding the Integrated Mathematics

## Prompt 1 - Reconstruct the three manuscripts as one stack

Explain the complete research stack from raw data/operator to verified execution.

Follow this chain:

**matrix/table/signal -> Clifford or phase representation -> cheap passport -> local/shared rotor proposal -> functional/numerical verification -> law + residual -> `.antcolony` / provenance -> CANT evidence gate -> digital or rotation-native execution.**

For each transition state:

- the mathematical object being manipulated;
- what information is preserved;
- what information can be lost;
- the evidence required before moving to the next layer;
- whether the claim is [E], [M], [I], [H], or [P].

End with one compact dependency diagram and a one-sentence statement of the strongest integrated thesis.

---

## Prompt 2 - Derive the load-bearing Clifford and phase results

Teach the mathematics that is actually load-bearing in the paper rather than every decorative analogy.

At minimum derive and interpret:

1. the exact `2 x 2` identification `Mat_2(R) ~= Cl_{2,0}` used by the microkernel;
2. the even/odd phasors `c_+ = E + iH` and `c_- = F + iG`;
3. the two-sided rotor phase law and the recovery of the two singular values from the conserved moduli;
4. the `4 x 4` Hodge-star split of bivectors into self-dual and anti-self-dual parts;
5. why ordered noncommuting rotor products cannot in general be replaced by an unordered mask or by `exp(sum G_i)`;
6. the total bivector-energy identity
   `E_wedge = 1/2[(tr G)^2 - ||G||_F^2] = e_2(lambda)`;
7. the connection to participation/effective rank;
8. why row-side `XX^T` and column-side `X^TX` answer different questions even though they share nonzero singular values;
9. the local-overlap rule in subspace-coupled joint diagonalization.

For every result explain what it **does not** imply.

---

## Prompt 3 - Build the ontology map: discrete, continuous, executable, physical

Construct a four-layer ontology for the integrated work:

1. **Discrete relational semantics** - keys, equality, multiplicity, JOIN, NULL, schema migration.
2. **Continuous geometry** - covariance, rank, rotations, subspaces, phase, chirality, temporal circulation.
3. **Verified executable structure** - functional organs, Queen/codebook, ordered genome, residual, Sentinel state, provenance.
4. **Physical execution** - CPU/GPU kernels, fused rotor IR, MZI/unitary meshes, scale paths, digital residuals.

For each layer identify:

- native objects;
- legal operations;
- invalid cross-layer substitutions;
- information that must be carried through an interface.

Pay special attention to the **Padding Fallacy** and to the statement that geometry may assist candidate search before an exact JOIN but may not redefine the JOIN itself.

---

# Group II - Verification, Criticism, and Falsification

## Prompt 4 - Audit PhaseFlow and Phase-JADE against classical numerical linear algebra

Act as a numerical-linear-algebra reviewer.

Audit the PhaseFlow, Phase-JADE, two-sided joint-SVD, complex branch, 4x4 macro-rotor, and golden-angle mechanisms.

For each mechanism:

- reconstruct its actual objective;
- identify its exact mathematical foundation;
- identify what is only a scheduling or initialization heuristic;
- summarize the reported positive and negative results;
- specify appropriate LAPACK/Jacobi/JAD baselines;
- define condition-number, orthogonality, residual, backward-error, runtime, allocation, and energy metrics;
- state what would make the route scientifically interesting even if it never beats LAPACK in general wall-clock speed.

Then design a public matrix-suite benchmark that could decisively validate or falsify the claimed useful regimes.

---

## Prompt 5 - Audit the Padding Fallacy and heterogeneous subspace coupling

Explain the **Padding Fallacy** precisely.

Suppose several matrices, sensors, clients, or modalities observe overlapping but non-identical coordinate sets. Analyze why zero-padding every object into a global ambient basis and applying one global rotation can create phantom energy, phantom constraints, or false agreement.

Then:

1. derive the subspace-coupled local-rotor rule;
2. construct at least two explicit counterexamples where global padding gives a misleading result;
3. distinguish axis absence from a measured zero;
4. analyze normalization and scale effects;
5. connect the result to partially overlapping sensor networks;
6. cautiously test the proposed analogy to federated learning and local skill/value spaces.

End by defining the experiment that would falsify the proposed federation generalization. Do not present the federation analogy as a proved consequence of the matrix theorem.

---

## Prompt 6 - Try to destroy the complete thesis

Act as a hostile but technically serious reviewer.

Attack the integrated thesis:

> Local algebraic structure can be promoted into verified executable knowledge only when it remains shorter, functionally faithful, semantically legal, and cheaper after full execution and verification accounting.

Try to falsify it through at least these routes:

- phase diagnostics add no candidate value beyond ordinary spectral statistics;
- PhaseFlow never wins in a meaningful numerical regime;
- bivector features collapse to known Gram quantities;
- orientation statistics are unstable or context dependent;
- local JAD provides no benefit over simpler preprocessing;
- learned rotor/Queen dictionaries fail to amortize on real models;
- residuals and metadata erase compression;
- Sentinel panels overfit;
- `.antcolony` adds complexity without interoperability benefit;
- fused rotor kernels remain slower than low-bit dense kernels;
- photonic conversion/calibration erases the memory-wall advantage;
- proposed federation creates worse incompatibilities than conventional methods.

For each failure mode specify:

1. a decisive benchmark;
2. the strong claim that dies if it fails;
3. the weaker result that would still survive.

Conclude with the **minimum evidence needed to keep the integrated programme scientifically alive**.

---

# Group III - Engineering and Implementation

## Prompt 7 - Design the Clifford-Phase Intermediate Representation

Turn the paper's **Clifford-Phase IR** proposal into an implementable compiler specification.

Start with primitives such as:

- `ROTATE2`
- `ROTATE4_CHIRAL`
- `ORDERED_ROTOR_WORD`
- `DIAG_SCALE`
- `LOWRANK`
- `SPARSE_RESIDUAL`
- `LOCAL_JAD`
- `SUBSPACE_JAD`
- `DENSE_FALLBACK`

Define:

- type signatures;
- axis and schema metadata;
- ordering / noncommutativity rules;
- shape and device constraints;
- residual ownership;
- provenance and validity scope;
- legal fusion and commutation rewrites;
- rollback / transactional semantics;
- CPU SIMD lowering;
- Apple Metal/MPS lowering;
- CUDA/Triton lowering;
- eventual MZI / analog lowering.

Then propose a conformance test suite. The compiler must be able to prove that an optimization did not silently change axis scope, ordering, residual ownership, or the declared Sentinel contract.

---

## Prompt 8 - Put Clifford/phase passports inside the ANT/CANT Firewall

Design a real experiment in which phase/Clifford diagnostics are used only as **CandidateDetectors**, never as commit evidence.

Candidate features may include:

- PhaseSignature;
- off-diagonal phase health;
- chirality imbalance;
- commutator stress;
- effective rank / participation ratio;
- temporal circulation;
- local shared-subspace overlap;
- twist / orientation measures.

Choose one domain, such as a 100-300M Transformer, tabular model, sensor network, or graph model.

Specify:

1. cheap screening;
2. candidate functional organs or transformations;
3. causal interventions;
4. rare/OOD/adversarial Sentinels;
5. independent holdout design;
6. leave-one-feature-family-out ablation;
7. runtime/bytes/energy accounting;
8. teacher-unloaded or source-independent replay where applicable.

The result must tell us whether the new geometry actually improves the recall-cost frontier rather than merely producing an attractive visualization.

---

## Prompt 9 - Design one benchmark suite spanning matrices, tables, models, and hardware

Create a single reproducible benchmark family for the full integrated stack.

It should contain four tiers:

**Tier A - Numerical matrices**  
Known spectra, degeneracy, ill conditioning, Jordan-like defects, complex cases, rectangular cases, approximate joint diagonalization.

**Tier B - Heterogeneous tables / sensors**  
Partially overlapping columns, unit/scale differences, missingness, temporal order, exact discrete keys, approximate entity-resolution tasks.

**Tier C - Functional model transformations**  
Rare organs, cancelling decoys, shared generators, heterogeneous codecs, model edits, `.antcolony` replay.

**Tier D - Execution**  
Dense BLAS, INT8/INT4, fused Clifford-Phase kernels, and a nonideal rotation-native emulator.

For each tier specify datasets/generators, metrics, negative controls, falsification thresholds, artifact formats, and what may or may not be promoted to the next tier.

---

# Group IV - Frontier Research and Cross-Domain Potential

## Prompt 10 - Subspace-coupled federation of verified laws

Develop the proposed idea of federating **verified executable laws** rather than blindly averaging opaque weights.

Each client/colony may have:

- a local axis/schema registry;
- a Queen/rotor dictionary;
- ordered genomes;
- private residuals;
- local Sentinels;
- provenance and validity domains.

Design a federation protocol where transformations may be shared only on evidenced overlapping subspaces.

Address:

- partial feature overlap;
- gauge/basis ambiguity;
- Procrustes/principal-angle matching;
- generator dictionary alignment;
- conflict detection;
- private axes;
- non-IID data;
- malicious/Sybil contributors;
- versioning through CANTGit;
- rollback;
- privacy leakage from shared subspace structure.

Compare against FedAvg, local-only models, shared-representation methods, and ordinary knowledge distillation.

State clearly what experimental result would show that the Padding-Fallacy analogy does **not** transfer to federated learning.

---

## Prompt 11 - Explore three ambitious bridges without overclaiming

Investigate these three proposed bridges separately.

### A. Temporal wedges as executable memory
Can a trajectory be represented as anchor + local rotor/Lie generator + explicit residual, with oriented wedge terms preserving regime changes or anomalies?

### B. The “Clifford Minotaur” as a candidate Sentinel feature family
Can twist, circulation, chirality, phase instability, or scalar/oriented disagreement add predictive information for independently labeled hallucination/contradiction failures beyond entropy, NLI, embeddings and self-consistency?

### C. Geometry-assisted database blocking
Can phase/effective-rank/subspace signatures improve approximate entity-resolution candidate generation before an exact discrete JOIN?

For each bridge:

1. formulate the weakest defensible hypothesis;
2. give strong classical baselines;
3. design negative controls;
4. define a decisive falsifier;
5. explain what remains useful if the ambitious hypothesis fails.

Do not merge the three hypotheses into one grand theory.

---

## Prompt 12 - Design the strongest next paper and research programme

Using the full integrated preprint, design the strongest follow-up work that would most increase scientific credibility rather than simply add more concepts.

The proposal must contain:

- a publication-ready title and abstract;
- one central falsifiable hypothesis;
- minimal new mathematics;
- a public reproducible dataset/model suite;
- strong LAPACK/BLAS/INT8/INT4/classical JAD baselines where relevant;
- an implemented Clifford-Phase IR or fused execution path;
- a Detection/Selection Firewall with blinded Sentinels;
- explicit law + residual accounting;
- `.antcolony` and CANTGit artifact release;
- full bytes/resident-memory/latency/energy/verification-cost accounting;
- negative results worth publishing;
- an external-replication plan;
- clear no-tapeout criteria before any custom photonic hardware work.

Then give a staged programme:

**Stage 0: immediate falsifiers** -> **Stage 1: medium-model / heterogeneous-data validation** -> **Stage 2: executable-memory federation and safety** -> **Stage 3: fused-runtime and nonideal hardware emulator** -> **Stage 4: only if all earlier gates pass, rotation-native hardware prototype**.

Finally identify one beautiful but premature idea that should be quarantined until the evidence base is stronger.
