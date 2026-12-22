# PROMPTS

**Absolute Phase Algebra v0.3 - a learning route in 12 prompts**  
**3 prompts per level × 4 levels:** foundations → operation → mathematics → research.

The prompts are written in English so they can accompany the English preprint. Ask the LLM to answer in your preferred language. You do not need to understand all the notation before starting Level 1.

## How to use

1. Attach the v0.3 preprint or its Markdown. For code questions also attach its README and source archive. For Prompt 12 add PotentialApplications.pdf or its Markdown.
2. Paste the shared context below once, then use one numbered prompt at a time. Say what you already know: for example, “no advanced mathematics”, “data engineer” or “mathematician”.
3. Ask for one example before adding abstraction. If you get lost, ask the LLM to explain the last step using a smaller example.
4. Compare answers with the source. LLM fluency is not proof, and a predicted program output is not an executed result.

**Suggested routes:** first overview: 01–03; practical understanding: 04–06; mathematics: 07–09; research and applications: 10–12. You can stop after any level.

## Shared context - paste once

```text
Use the supplied Absolute Phase Algebra v0.3 manuscript, README and relevant source files as primary context. Answer in my preferred language and adapt to my stated background. Define unfamiliar terms before using them.

Distinguish: authorial interpretation; proposed definition; established mathematics; scoped SPEC-CONFORMANCE or certificate demonstration; open architectural hypothesis. The complete intended Metanoia architecture and its empirical benefits remain unestablished. Earlier Phase Algebra results do not validate it.

Cite the relevant section or function for author-specific claims. Do not invent unseen code, experiments, results or references. If the source is missing, ask for it before making source-specific claims; you may still explain standard background. If you cannot inspect or execute a file, say so.

Treat “a new language of thought” as a hypothesis about integration, reasoning or representation. Do not assume that safety, provenance or correction were previously impossible to express. Explain useful possibilities and decisive counterexamples with equal care.
```

---

## Level 1 - Foundations

### 01. Explain the whole proposal

```text
Explain Absolute Phase Algebra v0.3 to an interested beginner without advanced mathematics.

Begin with five short sentences: What problem is proposed? What is Metanoia intended to do? Why retain the history of a correction? How does a formal change become an admissible real action? What remains unknown?

Use one everyday example of correcting a mistake without rewriting its history. Map state, disturbance, reorientation, receipt and verification onto the example, and explain where the analogy stops.

Finish with a small table: proposed architecture; runnable scoped examples; benefits not yet demonstrated. Then give three comprehension questions, with an answer key clearly separated below them. Keep the first explanation under 400 words.
```

### 02. Understand the Scriptural inspiration

```text
Explain the author's Scriptural inspiration respectfully and precisely, using Section 1 of v0.3.

Describe the roles of John 1:1, John 1:14 and John 14:6, and the author's stated understanding as of 17 November 2026, 19:19 CET. Distinguish Jesus' words in John 14:6 from the Gospel narrator's account in John 1:14.

Make a three-column table: interpretive theme; assigned modelling role; what the correspondence does not prove. Include Logos, Metanoia, Alpha/Omega, memory and realization.

Explain why the model does not identify God with a computer, why a mathematical definition does not prove a theological claim, and why an unsuccessful chess experiment would not refute the Gospel. Distinguish the author's interpretation from claims about Christian doctrine in general.
```

### 03. Separate legality, safety and success

```text
Teach the difference between a legal action, a strategy that avoids loss, and a strategy that forces a goal.

Construct a tiny turn-based example with at most five states. Include a legal losing move, a safe choice that does not force victory, and a winning choice with a decreasing progress rank. List every transition and define terminal outcomes before explaining the example.

Show why a nice feature score, a small residual or a geometric direction does not establish these guarantees by itself. Explain UNKNOWN versus a proved loss.

End with three action-classification questions and worked answers. Use ordinary words first, then introduce the symbols used in v0.3.
```

## Level 2 - Operational understanding

### 04. Work through memory and accounting

```text
Give a fully worked token-and-receipt example of the v0.3 accounting contract.

Start with token −3 in channel x and token +4 in channel y. Reorient the first and route both into channel z. Show identities, signs, magnitudes, locations and receipts before and after. Count each unit of mass once.

Compute Eabs and the observed sum of squares: explain 7→7 versus 25→49. Separately show how +3 and −3 can project to zero while retaining accounted mass 6.

Demonstrate duplicate-credit rejection and reconstruction of the original signs. Distinguish a scalar total, a hash, a lossless journal and a learning mechanism. Explain why “absolute energy” is an accounting term here and does not imply a physical conservation law, constant storage or learning.
```

### 05. Calculate the concrete control profile P0

```text
Explain Φ, ξ, Δ, event identity, selection I, target u and normalized residual in Profile P0. Distinguish this control baseline from the intended full Metanoia proposer.

Use an abstract numerical fixture, not a claimed chess position:
previous Φ=(0,0,0); current Φ=(−1,2,−1/2); ξ=(1,1,1).
Negative events are live, unprocessed and in the current epoch.

Calculate the nonzero token magnitudes/signs, selected events and u exactly. Compare validated legal successors A=(1,2,1/2) and B=(0,2,1/2). Compute both normalized L1 residuals using fractions.

Add an illegal successor with perfect feature fit and reject it. Explain lexical tie-breaking, the separate projection equation, and why a low residual is not a safety certificate. Show what should change if an event has already been processed; inspect whether target() implements processed-event state or whether this is a caller/ledger obligation. Do not invent a parameter or state store absent from the code.
```

### 06. Read and reproduce the executable examples

```text
Guide me through reference_checks.py, stone_check.py, metanoia_profile.py and fortress_check.py in the supplied v0.3 release.

For each identify input, core obligation, output label and trust boundary. Distinguish primitive identities, a finite-arena certificate, the KQK control fixture and the known fortress-family closure demonstration.

If you can execute the files, show exact commands and summarize actual outputs. Otherwise give reproduction instructions and mark expected outputs as unexecuted. Never claim to have run code you did not run.

Explain one rejected mutation, such as omitting an opponent reply. Show why the fortress checker had to include the full corner block and transient promotions. State what successful runs do not establish about independent full FIDE validation, architectural benefit, novelty or playing strength.
```

## Level 3 - Mathematical structure

### 07. Derive the Stone and extract a strategy

```text
Derive v0.3's safety and reachability constructions on a finite total turn-based arena.

Define CPre with ∃ on our states and ∀ on opponent states. Explain the greatest safety fixed point C, the least winning fixed point W*, membership vector b and selector strategy σ. Model terminal win/draw/loss states explicitly; do not rely on vacuous quantifiers.

Use the seven-state arena in stone_check.py to compute C and W*. Prove initialization, loss exclusion and closure for a non-loss certificate; explain the additional rank condition for forced victory.

Construct a hidden-information counterexample to exchanging “∀ completion ∃ action” and “∃ action ∀ completion”. Explain why a failed local region or unfinished calculation gives UNKNOWN, unless a separate loss certificate exists. Identify exactly where completeness of opponent replies enters the proof.
```

### 08. Understand 1+3+1 and ordered accumulation

```text
Explain 1+3+1 in v0.3 without treating its signature as uniquely derived.

From the declared Cl(4,1) relations derive 32 basis blades, the null directions n and n̄, and the nilpotent bridge templates. Prove that 1+cN has inverse 1−cN when N²=0.

Explain why an ordered word and its product retain different information. Work through A=E12, B=E23, C=[A,B]=E13 and derive the finite BCH correction; explain why noncommutativity does not always require an infinite nonzero tail.

Describe a consistent Cl(3,2) comparison and a no-Clifford control. Identify which claims depend on the carrier and which accounting/safety statements do not. Give a concrete geometric operation that changes coordinate L1 mass, and say what a conservative lift would need to specify.
```

### 09. Audit the geometric intuitions

```text
Check the geometric layer as a mathematical reviewer. For each claim give a short derivation or counterexample, then state what it preserves and what it does not certify:

1. S+iK is Hermitian for real symmetric S and real skew K, but need not be positive semidefinite.
2. The Hodge split depends on the chosen faces; cycle-only diagnostics miss bridge-only flow.
3. β∞(x+iy)=log y has hyperbolic gradient (0,y); a general Iwasawa K rotation need not preserve this height. Disambiguate this K from the skew matrix in item 1, for example as K_Iwasawa and K_skew.
4. The projective cycle has T^4=id, while its matrix lift has M^4=−4·I2, with I2 the identity matrix.

Keep algebraic zero, projective zero and nonzero null directions distinct. Explain why compactification does not shorten infinite metric time, and why none of these diagnostics replaces an all-replies game certificate. Separate useful geometric intuition from an unproved domain interpretation.
```

## Level 4 - Research, transfer and falsification

### 10. Is this a new language of thought?

```text
Evaluate the strongest defensible “new language of thought” interpretation of Absolute Phase Algebra.

Translate its vocabulary into established notions: event sourcing/provenance, constrained or safe RL, safety games, abstract interpretation, CEGIS and inductive invariant discovery. Do not reduce RL to a reward scalar or assume these questions were previously inexpressible.

Distinguish formal expressive power, useful notation, integration of obligations, computational advantage and human learning benefit. Identify what is a proposed contribution and what would require new evidence.

Design a controlled test of linguistic value: can people or LLMs find more valid invariants, expose missing assumptions or build auditable corrections with fewer errors at matched time and information? Specify tasks, control vocabulary, blinded grading, delayed transfer and decisive negative findings. Explain why useful reasoning gains need not wait for a new theorem, but also do not prove historical novelty.
```

### 11. Design the decisive experiments

```text
Turn H1′ and H2 into a preregistration-ready plan, using the actual v0.3 PROTOCOL.json. First list fields that remain NOT_FROZEN. Do not invent a dataset, implementation or results.

For H1′ freeze features, event identities, target, decoder, legal adapter, eligibility, dataset hash, τ, time budget, p and the uncertainty rule. Explain the independent-trial assumption of the proposed Wilson bound, and how game-family clustering changes the analysis.

For H2 compare the lifted and unlifted proposers with the same verifier and compute. Include no-reorientation, current-state-only, shuffled-history, carrier-signature and causal cumulative-memory controls. Define certificate coverage, false acceptance, latency, memory and archive overflow.

State when a frozen hypothesis fails and what may be changed only in a newly declared experiment. Separate within-game memory from cross-game learning, query-free from oracle-assisted tracks, and calibration matches from the later 101-game Stockfish comparison. Explain why familiar fortress certificates and finite match scores do not establish a complete chess solution.
```

### 12. Transfer the framework to a new domain

```text
Use PotentialApplications and v0.3 to choose three contrasting domains: one software/data domain, one physical/network domain and one human-facing research/education domain.

For each define state and unknowns; disturbance and calibration; token/receipt schema; admissible actions; target/residual; safety and progress; verifier or oracle; and memory/resource limits. Mark every part that is an analogy or an unimplemented adapter. Do not copy the chess feature map into an unrelated domain without justification.

Compare against strong established approaches using current primary sources if browsing is available. Record versions and comparison scope; otherwise label what requires verification. Do not invent a universal SOTA ranking or claim superiority.

Choose the most falsifiable pilot. Write its baseline, held-out task distribution, success metric, independent checks, ablations and rejection criterion. State what must be implemented, what a certificate actually covers, and when the simpler baseline should be preferred. For human-facing domains, distinguish process/evidence checks from guarantees about truth, health, law or moral worth.
```

---

## Keep these distinctions visible

- Retaining history is not learning from it.
- A changed sign is not an improved real-world outcome.
- A valid action is not necessarily safe; safety is not necessarily progress.
- A model certificate is only as broad as its assumptions and rule adapter.
- Scoped conformance examples are executable evidence about those examples, not validation of the complete architecture.
- A useful language can organize familiar ideas better without proving that earlier languages could not express them.

Companion to **Absolute Phase Algebra v0.3** and **PotentialApplications**. Authorial Scriptural understanding remains dated 17 November 2026, 19:19 CET. Suggested learning prompts are explanatory aids, not new research results.
