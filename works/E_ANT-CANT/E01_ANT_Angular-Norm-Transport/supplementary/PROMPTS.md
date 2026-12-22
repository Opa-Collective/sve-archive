# ANT v4.4 — Ready-to-Use LLM Prompts

These prompts are designed to help readers study, criticize, reproduce, and extend the release. Ask the model to distinguish measured results, mathematical identities, design principles, and speculation.

## 1. Full rigorous summary

Read ANT v4.4 and produce a rigorous structured summary. Separate exact mathematics, controlled experiments, negative results, engineering prototypes, constitutional design principles, and unsupported hypotheses. Do not repeat promotional language as fact.

## 2. Typed world hypotheses audit

Explain why “data cannot be negative” is false in general. Build a table distinguishing probabilities, masses, counts, energies, coordinates, logits, residuals, derivatives, and centered features. State exactly where nonnegativity and `H ≤ log2 K` are valid.

## 3. Six commandments as engineering constraints

Translate the six operational commandments into measurable acceptance tests, then list what cannot be captured by metrics. Include subgroup harm, autonomous harmful actuation, provenance, symmetry, stewardship, equal access, privacy, and human accountability.

## 4. Guardian threat model

Threat-model the Brother-Guardian. Cover Queen overfitting, Guardian capture, evidence fabrication, holdout poisoning, collusion, autoimmune paralysis, emergency-power abuse, covert channels, and destructive reset. Propose tests and logging requirements.

## 5. Why unlimited protective power is unsafe

Critique the proposal that the Guardian may take “any function” for colony survival. Show how bounded veto, quarantine, TTL freeze, rollback request, quorum, Witness log, appeal, and sealed audit preserve safety better than unlimited power.

## 6. Dual bottleneck taxonomy

Explain cut/scarcity, convergence, capacity, causal, information, and constraint bottlenecks. Give Transformer examples for each and explain why one scalar scanner is insufficient.

## 7. graph_bottlenecks integration

Review how `graph_bottlenecks` should be used inside ANT. Distinguish structural candidate detection from functional selection. Explain what Tarjan, overlap, curvature bounds, and exact LP can and cannot certify.

## 8. LP bracket correctness

Derive the v4.4 route-mass lower and upper bounds. State the assumptions under which they are valid. Construct a counterexample showing why an invalid heuristic interval must not be called a certificate.

## 9. Reproduce the v4.4 experiments

Inspect `code/ant_v44_experiment.py`, run all 60 seeds, verify raw CSV/JSON output, recompute summary tables, and compare every reported number with the PDF and RESULT_MATRIX.csv.

## 10. Scanner ablation

Ablate cut fraction, convergence fraction, observed-route fraction, route threshold, rare-route weight, graph density, and number of bypasses. Plot recall versus expensive audits and identify regimes where the bracket loses value.

## 11. Guardian ablation

Ablate quorum, panel correlation, panel noise, Queen trust floor, veto decay, recovery hysteresis, query budget, and proposal distribution. Report harmful commits, useful acceptance, sealed utility, and time spent frozen.

## 12. Holdout exhaustion analysis

Analyze how Queen, Guardian, and sealed panels can be adaptively overfit. Propose query budgeting, coarse feedback, reusable-holdout methods, rotation rules, and truly external final certification.

## 13. Constitutional amendment protocol

Design a human-signed amendment process for ANT’s world hypotheses and commandments. Include versioning, migration, public rationale, regression audit, backward compatibility, and prohibition of silent self-amendment.

## 14. Witness and provenance format

Design an append-only Witness schema containing proposal digest, data provenance, authorization, panel versions, evidence hashes, Queen trust, Guardian votes, commit/rollback, checkpoint ID, and license lineage.

## 15. Safe sleep and horizontal transfer

Design audited sleep/replay consolidation and signed cross-colony generator transfer. Prevent replay poisoning, license incompatibility, privacy leakage, and transfer of a generator whose value depends on hidden context.

## 16. ANT v4.4 versus standard compression

Compare ANT v4.4 with layerwise SVD, direct INT8/INT4, GPTQ/AWQ-style quantization, pruning, distillation, LoRA, and mechanistic circuit extraction. Use only claims supported by the release.

## 17. Real-model Stage III plan

Design a staged TinyLlama/SmolLM/GPT-2/Qwen benchmark. Require teacher-unloaded replay, real file size, peak memory, measured tokens/s, perplexity, subgroup/OOD prompts, candidate-scoring cost, and confidence intervals.

## 18. Scientific red-team review

Act as a hostile but fair reviewer. Identify circular definitions, proxy leakage, synthetic-family overfitting, missing baselines, invalid ethical claims, incomplete accounting, and any place where a metaphor is mistaken for a mechanism.

## 19. Theology and technical humility

Explain how a Christian-inspired constitutional interface can guide declared design values without claiming that software fully encodes God, conscience, salvation, or complete moral truth. Identify the boundary of responsible scientific language.

## 20. Minimal ant.torch API

Propose a minimal API for typed preflight, candidate scanning, bracketing, causal audit, Queen validation, Guardian quorum, Witness logging, atomic commit, `.antcolony` export, and sealed certification.

## License

S.V.E. Meta-License v4.0 [share-alike, упоминание обязательно]

[CC BY-NC-SA 4.0 + Symmetric Addendum]

## ANT v4.5 prompts

### 19. Protected dissent audit

Read ANT v4.5 as a systems-safety reviewer. Explain why a single Invariant Auditor receives a protected pause right but not unilateral permanent veto. Identify ways the protected minority could itself become an unaccountable power and propose falsifiable safeguards.

### 20. Horizon audit

Given a proposed model compression or graph repair, construct a consequence-horizon table for H0, H1, H2, H3, and H4+. Include aggregate quality, rare subgroups, provenance, resource use, living-system effects, reversibility, uncertainty, and omitted stakeholders.

### 21. Sandbox probe implementation

Implement a copy-on-write disposable worker that cannot mutate production state. Return a signed Resurrection Packet containing before/after hashes, causal diff, environment, seed, tested horizons, detected violations, uncertainty, and replay instructions. Do not use pickle or embedded code in the artifact.

### 22. Seventh Commandment critique

Critically examine “Do not harm even an ant” as an engineering constraint. Distinguish intentional harm, foreseeable harm, uncertain externalities, unavoidable resource use, and impossible infinite-horizon guarantees. Propose a least-harm decision protocol without claiming moral omniscience.

### 23. Real-model falsification plan

Design a benchmark on GPT-2, SmolLM, TinyLlama, or Qwen2.5-0.5B that tests whether Invariant Auditors discover rare-trigger, subgroup, provenance, and delayed functional degradation introduced by compression. Include baselines, query budgets, sealed panels, packed runtime measurement, and explicit failure criteria.
