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
- revision history.

Then design merge, fork, revert, and protected-kernel semantics.

Give a small JSON/YAML example and a conformance test suite.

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

---

## Prompt 9 — Design the decisive FSIM benchmark

Turn the “one-touch collapse” idea into a publishable experiment.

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

Define primary metrics, placebo controls, false-collapse rate, held-out tests, preregistered killers, and reproducibility artifacts.

---

# Group IV — Research Frontier & Synthesis

## Prompt 10 — Formalize epistemic technical debt

Develop the paper’s corrected replacement for “truth is always shorter than falsehood.”

Define an **MDL repair-debt** framework in which an ontology receives a stream of observations and may add auxiliary assumptions to survive contradictions.

Investigate:

- coding-language dependence;
- model-class dependence;
- true but complex worlds;
- simple false models;
- deceptive vs honestly mistaken models;
- phase transitions in repair cost;
- relation to Bayesian evidence and prediction loss.

State at least one theorem candidate and one decisive counterexample that could kill the programme.

---

## Prompt 11 — Federated ontology engineering

Design a network in which multiple people, organizations, or AI agents maintain different ontology repositories with partially overlapping axioms and evidence.

Develop protocols for:

- shared-subgraph discovery;
- incompatible kernels;
- local floors;
- semantic merge / fork;
- provenance-preserving federation;
- Byzantine or adversarial members;
- hidden test suites;
- content-addressed negative results;
- “mirror audit” of both sender and receiver.

Do **not** import a 1/3 BFT threshold unless you first specify a consensus and network model from which that bound follows.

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

Prefer a paper that tests the **engineering core** — typed ontologies, adversarial CI, partial-order/floor decision-making, or MDL repair debt — rather than adding new metaphysics.

Also identify:

1. one idea that should be **deferred** because it is currently too speculative;
2. one result that would be a failure of the hypothesis but still a major scientific contribution;
3. a three-stage path from **prototype → independent replication → real-world pilot**.
