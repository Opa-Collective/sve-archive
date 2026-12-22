# PROMPTS.md

## FSIM: The Open Door — Guided LLM Exploration

Attach **FSIM: The Open Door** and, when useful, the underlying source papers. Then paste one prompt below.

The prompts are arranged in four groups of three, with increasing depth:

1. **Architecture & Understanding**
2. **Formal Audit & Falsification**
3. **Implementation & Experiment Design**
4. **Research Frontier & Synthesis**

A separate **Prompt 0** lets the reader specify their own background and interests.

### Common instruction for all prompts

Treat the supplied documents as the primary source corpus. Maintain the paper’s epistemic types:

- `[F]` formal / established mathematical result;
- `[E]` empirical or historical claim reported by a source;
- `[B]` bridge premise connecting mathematics to ethics, politics, psychology, etc.;
- `[H]` research hypothesis;
- `[T]` theological / metaphysical premise;
- `[M]` metaphor or design vocabulary;
- `[P]` proposed extension;
- `[W]` open wound / unresolved limitation;
- `[X]` interface to another S.V.E. programme.

Never upgrade a metaphor into a theorem, a theological premise into an empirical result, AI agreement into independent validation, or personal commitment into proof of truth. Do not treat institutional rejection, silence, or aggression as automatic confirmation of the challenged claim.

Version 1.1 also distinguishes a **portable engineering core** from declared worldview profiles. A Christian, human-rights, contractualist, or other terminal kernel may instantiate the architecture, but no profile receives truth from the tooling. Treat semantic diff, epistemic technical debt, ontology drift, NLP extraction, and the secular/confessional fork as research objects that still require implementation and external validation.

---

# Prompt 0 — Personal Ontology Research Navigator

I am reading **FSIM: The Open Door**, a synthesis of the S.V.E. open-architecture papers and the FSIM ontology-engineering programme.

My background:
**[WRITE HERE]**

What interests me most:
**[WRITE HERE]**

What I want to build, test, criticize, or understand:
**[WRITE HERE]**

Preferred depth:
**[plain-language / philosophical / mathematical / AI-engineering / governance / theological / research-level]**

Please:

1. identify the sections most relevant to me;
2. explain the minimum conceptual vocabulary I need;
3. distinguish formal results from bridge premises, hypotheses, metaphors, and theological claims;
4. identify the strongest open wound relevant to my interests;
5. recommend an efficient reading order;
6. propose three questions I should ask next;
7. propose one small experiment or adversarial test I could actually perform.

Do not merely summarize the paper. Build a research route tailored to my interests.

---

# Group I — Architecture & Understanding

## Prompt 1 — Reconstruct the whole architecture

Reconstruct the integrated argument from beginning to end:

**trolley calculus → Realpolitik calculus → open architecture → Red Team → FSIM/SVE ontology engineering.**

For each transition explain:

- what object is being criticized or constructed;
- what the formal result actually establishes;
- which bridge premise is required;
- what survives the critique;
- what remains unresolved.

End with one compact diagram of the whole programme and a one-paragraph explanation of why **FSIM is not simply another theorem in the earlier series**.

---

## Prompt 2 — Five collapses, five dual axioms

Build a precise duality map between:

- the five collapse modes of *The Bankruptcy of Trolley Calculus*;
- the R1–R5 critique of sealed-board Realpolitik;
- the A1–A5 open architecture of *Hello, World*;
- the Totalization Lemma;
- the Red Team attacks.

For every row answer:

1. What fails in the sealed architecture?
2. What replaces it in the open architecture?
3. Is the replacement a theorem, axiom, empirical claim, or theological premise?
4. What would break the replacement?

Do not force symmetry where the source does not establish one.

---

## Prompt 3 — FSIM translated from metaphor into engineering

Take the FSIM vocabulary — Semmelweis, Noah’s Ark, immune system, vaccine, Room 101, Koschei, Jacob’s Ladder, Ultimate Sincerity, git branches, genesis blocks, reflogs, mirror FSIM — and translate each item into:

- the useful design intuition;
- a possible operational variable;
- a falsifiable hypothesis;
- the category error that must be avoided.

Pay special attention to the synthesis’s corrections concerning Gödel, Kolmogorov complexity, Brouwer fixed points, quantum no-cloning, the Halting Problem, BFT thresholds, and quantum-observation metaphors.

---

# Group II — Formal Audit & Falsification

## Prompt 4 — Attack the strongest formal claims

Act as a hostile but mathematically careful reviewer.

Audit:

- lexical dignity / non-representability;
- incomparability and partial orders;
- moral holonomy;
- aggregation impossibility;
- Goodhart stability;
- Gödel/Tarski self-certification limits;
- the Totalization Lemma;
- the consistency-by-model construction;
- the Red Team self-audit asymmetry;
- the fiducial symmetry proposition.

For each claim identify exactly:

- theorem assumptions;
- bridge premise;
- possible equivocation;
- strongest counterexample;
- weakest claim that survives if the strong form fails.

The goal is to **type-check**, not to praise or dismiss.

---

## Prompt 5 — Try to destroy FSIM

Treat the central FSIM hypotheses as guilty until demonstrated.

Attack at minimum:

- “one-touch collapse”;
- Ultimate Sincerity as a verification primitive;
- “truth is shorter than falsehood”;
- Semmelweis reflex;
- ego-grounding taxonomy;
- immunological memory;
- Jacob’s Ladder / scale invariance;
- decentralized Logos;
- 4+1 AI;
- Noah’s Ark knowledge preservation.

For each:

1. state the strongest version;
2. explain why the present evidence is insufficient, if it is;
3. design the cheapest killer experiment;
4. state what remains useful if the claim fails.

End by ranking the **five experiments that should be run before any new metaphysical extension is written**.

---

## Prompt 6 — Audit the auditor

Use the Red Team and “mirror FSIM” ideas to audit **the synthesis itself**.

Look for:

- self-sealing claims;
- theorem laundering;
- asymmetrical standards applied to rival worldviews;
- historical cherry-picking;
- hidden normative premises;
- places where a negative floor quietly becomes a positive utility function;
- places where “declared anchor” becomes “privileged anchor”;
- places where the paper’s own rhetoric outruns its evidence.

Produce a revision log: **claim → attack → verdict → proposed patch → remaining wound**.

Also run the v1.2 self-tests: bounded semantic integrity, anti-immunization, portability across worldview profiles, implementation status of git semantics, semantic-diff tractability, ontology drift, and NLP-extraction hallucination risk.

---

# Group III — Implementation & Experiment Design

## Prompt 7 — Build the Ontology Commit schema

Design a practical machine-readable schema for the paper’s proposed **Ontology Commit**.

It must represent:

- claims;
- type (`formal`, `empirical`, `normative`, `theological`, `metaphor`, `hypothesis`, etc.);
- premises / axioms;
- evidence and source hashes;
- bridge premises;
- scope;
- falsifiers / killers;
- dependencies and contradictions;
- provenance / authorship;
- consequence ownership;
- status (`draft`, `quarantine`, `merged`, `reverted`, `unknown`);
- revision history;
- exact source-span/hash bindings for extracted claims;
- ontology-migration metadata;
- an epistemic-debt vector `(contradictions, unsupported claims, untested bridges, repair complexity, staleness)`.

Then design merge, fork, revert, protected-kernel, semantic-diff, and migration semantics. Add a **conservative semantic merge** contract: common-core extraction, minimal-unsatisfiable-core / minimal-correction-set conflict localization, profile/floor compatibility, and explicit `INCOMPARABLE` / `FORK` results when no safe amalgam exists.

Also define an **Ontology Card** and machine-readable **Ontology Bill of Materials (OBOM)** containing profile/version lineage, sources, bridges, killers, floors, open wounds, dependency-centrality rankings, consequence owners, test status, and epistemic-debt coordinates.

Give a small JSON/YAML example and a conformance test suite. Include one Christian profile and one secular profile over the same portable core, and make their dependencies explicit rather than claiming equivalence.

---

## Prompt 8 — Implement SVE Ontology CI

Design the six-gate CI pipeline proposed in the paper:

1. syntax/type/consistency;
2. subject + negative floor;
3. empirical evidence;
4. declared terminal anchor;
5. adversarial/falsification;
6. consequence ownership.

For every gate specify:

- inputs;
- deterministic checks;
- model-assisted checks;
- human-review points;
- false-positive risks;
- safe failure mode;
- audit log format.

The pipeline must support **ABSTAIN / QUARANTINE / REQUEST-EVIDENCE / MERGE / REVERT**, not only pass/fail.

Add an optional **NLP-to-ontology excavation stage** before Gate 1. The LLM may propose claims and relations only if each item is bound to a recoverable source span. Design hallucination Sentinels and an adversarial second extractor; extraction disagreement must be preserved rather than averaged away.

Add a threat model covering theorem laundering, source-span spoofing, scope smuggling, profile shadowing, consequence-owner spoofing, adversarial merge, parser capture, and visible-test Goodharting. For each attack specify a prevention or detection control.

---

## Prompt 9 — Design the decisive FSIM benchmark

Turn the “one-touch collapse” idea into a publishable experiment using the paper’s **Bounded Collapse Protocol (BCP)**.

Construct a benchmark of finite ontologies containing:

- planted contradictions;
- subtle but consistent minority theories;
- hidden dependency failures;
- empirical falsehoods;
- metaphors deliberately designed to trigger theorem laundering;
- adversarial self-sealing ontologies.

Compare:

- ordinary human critical review;
- generic LLM critique;
- 4-role multi-model review;
- structured SVE Ontology CI;
- FSIM challenge packets.

Pre-register `BCP = (O, C, B, E, B_baselines, K)` — target ontology, challenge constructor, interaction/token budget, allowed collapse events, matched baselines, and killer. Allowed collapse events should be disjoint where possible: contradiction certificate, named premise retraction, pre-registered prediction failure, or model non-existence. Explicitly exclude silence, anger, ridicule, or popularity as truth evidence.

Define primary metrics, placebo controls, false-collapse rate, held-out tests, preregistered killers, and reproducibility artifacts.

---

# Group IV — Research Frontier & Synthesis

## Prompt 10 — Build the semantic-diff and epistemic-debt engine

Turn the v1.2 computational-ontology sections into an implementable research design.

Represent an ontology as a typed claim graph and define a semantic diff that detects changes in:

- claims and claim types;
- premises and dependency edges;
- evidence/source bindings;
- scope;
- terminal anchors;
- consequence ownership;
- contradictions and resolved contradictions.

Then formalize the epistemic-debt vector

`D_t = (C_t, U_t, B_t, R_t, S_t)`

for contradiction burden, unsupported claims, untested bridge premises, repair complexity, and staleness.

Address computational complexity explicitly. Do not assume exact minimum repair is cheap: compare bounded logical search, MUS/MCS/Max-SAT-style exact methods on small instances, and approximate shortlisting on larger ones.

Add **repair codelength** as an orthogonal longitudinal quantity: the description length of auxiliary axioms, bridge premises, scope restrictions, and exception logic introduced only to preserve a protected conclusion.

Design benchmarks, calibration metrics, one theorem candidate, and one decisive result that would show the debt construct adds no predictive value beyond ordinary issue counts. Include how debt is exposed in an OBOM without collapsing the vector into a misleading universal scalar.

---

## Prompt 11 — Dynamic and federated ontology engineering

Design a network in which people, organizations, and AI agents maintain **time-varying** ontology repositories with partially overlapping axioms and evidence.

Develop protocols for:

- ontology snapshots `G_t` and semantic migrations `m_{t→t+1}`;
- renamed, split, merged, deprecated, and breaking claims;
- regression tests for declared invariants;
- shared-subgraph discovery;
- incompatible worldview profiles / terminal kernels;
- local floors;
- conservative common-core semantic merge;
- minimal-unsatisfiable-core / correction-set certificates;
- explicit non-mergeability / fork;
- provenance-preserving federation;
- adversarial or Byzantine members;
- hidden test suites;
- content-addressed negative results;
- “mirror audit” of both sender and receiver.

Specify when a migration is safe, when it is breaking, and when federation must refuse merge. Do not assume a unique Least Common Ontology exists; analyze non-unique and impossible amalgams explicitly. Do **not** import a 1/3 BFT threshold unless you first specify a consensus and network model from which that bound follows.

---

## Prompt 12 — Design the strongest next paper

Using **FSIM: The Open Door** and its source papers, propose the strongest follow-up paper that would move the programme from architecture to evidence.

It must contain:

- one precise research question;
- one central falsifiable hypothesis;
- a minimal formalization;
- a real implementation;
- a benchmark with baselines;
- adversarial controls;
- explicit negative-result value;
- preregistered killers;
- reproducible artifacts;
- an external-replication plan;
- a publication-ready title and abstract.

Prefer a paper that tests the **engineering core** — typed ontologies, semantic diff, conservative semantic merge, Ontology Cards/OBOMs, source-grounded NLP extraction, adversarial CI, profile portability, partial-order/floor decision-making, bounded-collapse benchmarking, or epistemic repair debt — rather than adding new metaphysics.

Also identify:

1. one idea that should be **deferred** because it is currently too speculative;
2. one result that would be a failure of the hypothesis but still a major scientific contribution;
3. a three-stage path from **prototype → independent replication → real-world pilot**.

Prefer the smallest paper that could decisively answer one of these v1.2 questions: **Can two ontologies be merged conservatively? Does an Ontology Card improve auditability? Does repair codelength predict failure? Or does structured FSIM challenge beat equal-budget ordinary critique?**
