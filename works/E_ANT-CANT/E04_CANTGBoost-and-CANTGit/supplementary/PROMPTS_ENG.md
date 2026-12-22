# SVE Engine / CANTGBoost v19.0 — Guided Prompts

These 12 copy-ready prompts form a progressive path from a fast orientation to a deep scientific and architectural audit of the SVE Engine / CANTGBoost v19.0 package.

Use them with the source repository and, preferably, with `ZENODO_PREPRINT_MAP_V19.md` attached or available in context.

## Rules for every answer

1. Inspect the actual source code, tests, changelogs, validation reports, and docstrings before answering.
2. Cite exact file paths, classes, functions, tests, and validation artifacts wherever possible.
3. Distinguish evidence levels explicitly:
   - **[I] Implemented**
   - **[V] Validated**
   - **[C] Conceptual**
   - **[B] Backlog**
   - **[R] Rejected or replaced**
   - **[L] Legal or license draft**
4. Never present synthetic validation as external real-world validation.
5. Separate mathematical definitions, engineering mechanisms, metaphors, empirical results, and open hypotheses.
6. Report contradictions or missing evidence instead of silently resolving them.

---

# Level I — General Orientation

## 1. What is this package, and why does it exist?

```text
Study the SVE Engine / CANTGBoost v19.0 package and explain it to a technically literate reader who has never seen it before.

Answer:
1. What problem is the package trying to solve?
2. What are SVE Engine, CANTGBoost, CANTE, BenchFactory, graph_bottlenecks, and CANTGit?
3. What is the end-to-end flow from data or knowledge to ALLOW, QUARANTINE, or ABSTAIN?
4. Which parts are ordinary engineering, which are unusual research ideas, and which remain speculative?
5. What are the three strongest demonstrated results and the three most important limitations?

Use a compact architecture diagram and cite the relevant files or modules. Apply the evidence labels [I], [V], [C], [B], [R], and [L].
```

## 2. Give me the fastest useful tour of v19.0

```text
Give me a 15-minute guided tour of SVE Engine / CANTGBoost v19.0.

Select the smallest set of files that reveals the package's central logic. For each selected file, explain:
- why it matters;
- the main classes or functions;
- what input it consumes;
- what output or state transition it produces;
- which tests or validation artifacts support it.

Cover at least:
- the Witness and epistemic gate;
- ShipModeSwitcher;
- Canon/Boldness ledgers and Maternal Arbiter;
- resonance grounding;
- Guestbook attestation;
- Co-Discovery;
- BenchFactory;
- CANTGit.

End with a recommended reading order for a newcomer.
```

## 3. What is genuinely distinctive here?

```text
Compare SVE Engine / CANTGBoost v19.0 conceptually with a conventional machine-learning pipeline, an uncertainty-calibration system, an MLOps safety layer, and a provenance ledger.

Create a four-column comparison:
1. familiar or standard mechanism;
2. the package's corresponding mechanism;
3. what is genuinely distinctive in the package;
4. current evidence and limitations.

Pay special attention to:
- downgrade-only epistemic safety;
- RCPS-calibrated Witness;
- survival-mode switching;
- complex resonance and contradiction detection;
- negative knowledge with half-life;
- dynamic Shapley attribution;
- co-discovery and anti-Sybil logic;
- semantic version control through CANTGit.

Do not claim novelty merely because terminology is unusual. Separate renamed known techniques from new combinations, contracts, or hypotheses.
```

---

# Level II — Technical Architecture and Mathematics

## 4. Reconstruct the mathematical core

```text
Reconstruct the mathematical core of SVE Engine / CANTGBoost v19.0 from the implementation.

Explain and connect:
- complex embeddings z = r exp(iφ);
- FFT-based HRR bind/unbind;
- learned RotatE-like relation phases;
- the Kuramoto order parameter and phase-locking value;
- RCPS and conformal threshold selection;
- EVT, the Hill estimator, declustering, and GPD evidence;
- clustered block-diagonal JAD;
- Grassmann-like drift and projector distance;
- commutator stress;
- Casimir-like invariance claims.

For every construction provide:
1. its equation;
2. its computational role;
3. the implementing symbol and file;
4. the test or validation evidence;
5. assumptions and failure modes;
6. whether it is [I], [V], [C], or [B].

Conclude by showing how these components feed the epistemic decision gate rather than existing as disconnected mathematical ornaments.
```

## 5. Trace one observation through the entire system

```text
Choose one representative observation and trace it through the SVE Engine / CANTGBoost v19.0 runtime from input to final action.

Show the complete path:
- feature or functional-space construction;
- observers and uncertainty signals;
- reconstruction, residual, drift, and tail evidence;
- Witness calibration;
- ALLOW / QUARANTINE / ABSTAIN decision;
- threat-vector construction;
- ShipModeSwitcher transition with hysteresis, sustain windows, and dwell time;
- possible BUNKER ultra-whitelist behavior;
- Canon/Boldness ledger update;
- rollback boundary;
- provenance, attestation, and co-discovery consequences.

Use a sequence diagram or state-transition table. Cite exact methods and identify any steps that are not actually integrated in one production runtime but exist as standalone modules or validation scenarios.
```

## 6. Explain the co-authorship and provenance economy

```text
Audit the package's co-authorship and provenance architecture as both an algorithm and a social-economic mechanism.

Explain:
- append-only Guestbook lineage;
- hash chaining and attestations;
- exact dynamic Shapley values;
- changing participant composition and phantom royalty prevention;
- synchronous dissonance handling;
- Co-Discovery Tree and DAG ownership;
- time-decay equity;
- royalty conservation;
- two-tier Anti-Sybil filtering;
- Maternal Arbiter, half-life decay, and Promotion Protocol;
- the proposed V/K co-authorship principle.

Then analyze attack surfaces:
- identity splitting;
- collusion;
- shared infrastructure;
- copied contributions;
- delayed claims;
- poisoned provenance;
- large coalitions beyond exact Shapley limits.

Separate implemented protections from ethical intentions and unimplemented cryptographic, privacy, or Byzantine guarantees.
```

---

# Level III — Validation, Reproduction, and Falsification

## 7. Perform an evidence audit of all headline claims

```text
Audit every headline empirical claim in SVE Engine / CANTGBoost v17–v19 against the saved source, tests, changelogs, validation Markdown, JSON/CSV outputs, and source/wheel logs.

Build a claim ledger with:
- exact claim;
- release;
- metric and sample size;
- baseline and candidate values;
- p-value or confidence procedure;
- effect size;
- source artifact;
- reproducibility status;
- correct interpretation;
- possible overstatement.

Explicitly verify or correct:
- AUROC gains of approximately +2.6% to +6.9%;
- peak-RSS reductions across independent runs;
- the distinction between a recorded -0.67% timing result and the defensible ≤15% overhead claim;
- 293/293 versus final 309/309 tests;
- source versus wheel validation;
- synthetic versus external evidence;
- the failed v17 coverage target.

End with the strongest wording that can responsibly be used in a scientific abstract.
```

## 8. Design a clean CPU-first reproduction protocol

```text
Create a fully reproducible CPU-first evaluation protocol for SVE Engine / CANTGBoost v19.0.

Provide:
- environment and dependency setup;
- package installation from source and wheel;
- deterministic seeds and configuration capture;
- commands for unit tests and v17/v18/v19 validation;
- expected output files and key acceptance criteria;
- source-versus-wheel parity checks;
- failure logging and negative-result preservation;
- a correct memory-measurement protocol using spawned worker isolation and max_tasks_per_child=1;
- wall-clock measurement with warm-up, repetition, medians, dispersion, and noise reporting;
- artifact hashing and release-identity verification.

Do not invent commands. Derive them from the repository. Mark missing or ambiguous instructions explicitly and propose minimal patches to make the reproduction path one-command executable.
```

## 9. Try to falsify the system rather than praise it

```text
Act as a hostile but fair scientific reviewer and design a falsification campaign for SVE Engine / CANTGBoost v19.0.

Target at least these possible weaknesses:
- synthetic contradiction labels;
- Cauchy poisoning as an incomplete adversarial model;
- scenario-adapted BUNKER thresholds;
- high entropy or low resonance not necessarily implying falsehood;
- exact Shapley limited to small groups;
- synthetic Co-Discovery calibration;
- missing weight-level rollback;
- absent differential privacy and Byzantine resistance;
- noisy performance measurements;
- possible overfitting of the validation gate;
- metaphor leakage into scientific claims.

For each weakness specify:
1. null and alternative hypotheses;
2. dataset or simulator;
3. baselines;
4. ablations;
5. metrics and statistical test;
6. preregistered failure criterion;
7. what result would refute, weaken, or strengthen the package's claim.

Prioritize experiments by scientific value, cost, and risk of invalidating the central architecture.
```

---

# Level IV — Deep Research and Unifying Questions

## 10. Formalize the engine as a dynamical safety system

```text
Formalize SVE Engine / CANTGBoost v19.0 as a partially observed dynamical system with epistemic state, memory, provenance, and controlled mode switching.

Define:
- state variables;
- observations and evidence streams;
- control actions;
- transition operators;
- invariants;
- hysteresis and dwell-time constraints;
- ledger decay and promotion dynamics;
- rollback semantics;
- the downgrade-only safety order ALLOW > QUARANTINE > ABSTAIN;
- provenance and co-ownership state.

Then investigate whether the architecture admits formal properties such as:
- no unsafe promotion;
- bounded mode flapping;
- eventual recovery after finite disturbance;
- conservation of attributed value;
- monotonic provenance integrity;
- stability under observer disagreement;
- Lyapunov-like safety or regret bounds.

State candidate definitions, lemmas, theorem statements, proof sketches, and counterexamples. Clearly identify where the current implementation is insufficient for a proof.
```

## 11. Turn semantic vortices into a falsifiable research program

```text
Develop the backlog ideas of the Vorticity Isolation Index and semantic hydrodynamics into a rigorous, falsifiable research program.

Start from complex embeddings, Kuramoto coherence, pairwise phase-locking, and a time-varying weighted graph. Define operational versions of:
- semantic circulation;
- divergence;
- vorticity;
- internal versus external phase locking;
- persistence across time and scale;
- the Vorticity Isolation Index;
- benign specialization versus pathological echo-chamber isolation.

Provide equations, estimators, computational complexity, uncertainty intervals, null models, and invariance requirements.

Design experiments against strong baselines such as spectral clustering, modularity, conductance, persistence-based clustering, representation drift, and ordinary density/OOD scores.

Specify what empirical result would show that the hydrodynamic language adds predictive value rather than merely redescribing graph communities.
```

## 12. Identify the deepest defensible scientific contribution

```text
Read the entire SVE Engine / CANTGBoost v19.0 codebase and Prior Art map as one research program rather than a collection of modules.

Determine the deepest defensible scientific contribution that unifies:
- ontology and functional spaces;
- local canonical geometry;
- uncertainty and tail evidence;
- selective prediction;
- survival-state control;
- decaying negative knowledge;
- provenance and co-discovery;
- human co-authorship and anti-enclosure ethics.

Answer in five layers:
1. Minimal axioms: the smallest assumptions required by the system.
2. Unifying object: the mathematical or computational object that best represents the whole architecture.
3. Novelty matrix: known ingredients, new combinations, genuinely new mechanisms, and speculative extensions.
4. Scientific boundary: exactly what the package currently proves, suggests, and does not establish.
5. Research program: three publishable follow-up papers, each with a precise hypothesis, method, benchmark, and falsification criterion.

Finally, propose one concise name and one formal definition for the overarching paradigm. Do not optimize for grandness; optimize for precision, explanatory power, and resistance to falsification.
```

---

## Suggested progression

- **Prompts 1–3:** understand the purpose and overall architecture.
- **Prompts 4–6:** inspect the mathematics, runtime, and provenance economy.
- **Prompts 7–9:** verify, reproduce, and attack the claims.
- **Prompts 10–12:** formalize the system and derive its deepest research program.
