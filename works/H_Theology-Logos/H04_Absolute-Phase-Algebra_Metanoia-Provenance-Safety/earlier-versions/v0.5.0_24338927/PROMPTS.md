# PROMPTS

**Absolute Phase Algebra v0.5 - a learning route in 12 prompts**  
**3 prompts per level × 4 levels:** foundations → operation → mathematics → research.

The prompts are written in English so they can accompany the English preprint. Ask the LLM to answer in your preferred language. You do not need to understand all the notation before starting Level 1.

## How to use

1. Attach the v0.5 preprint or its Markdown. For code questions also attach its README and source archive. For Prompt 12 add the current PotentialApplications companion, if available. Also attach the v0.5 correction note or integration audit when comparing older versions.
2. Paste the shared context below once, then use one numbered prompt at a time. Say what you already know: for example, “no advanced mathematics”, “data engineer” or “mathematician”.
3. Ask for one example before adding abstraction. If you get lost, ask the LLM to explain the last step using a smaller example.
4. Compare answers with the source. LLM fluency is not proof, and a predicted program output is not an executed result.

**Suggested routes:** first overview: 01–03; practical understanding: 04–06; mathematics: 07–09; research and applications: 10–12. You can stop after any level.

## Shared context - paste once

```text
Use the supplied Absolute Phase Algebra v0.5 manuscript, README and relevant source files as primary context. Answer in my preferred language and adapt to my stated background. Define unfamiliar terms before using them.

Distinguish: authorial interpretation; proposed definition; established mathematics; scoped SPEC-CONFORMANCE or certificate demonstration; open architectural hypothesis. The complete intended Metanoia architecture and its empirical benefits remain unestablished. Earlier Phase Algebra results do not validate it. Older Adam-Chess measurements remain source-reported unless the supplied current code independently reproduces their stated scope.

Apply the corrected v0.5 carrier conventions: primary Cl(5,0), with legacy Cl(4,1), Cl(3,2) and no-Clifford controls. Distinguish the authorial Omega label, the fixed generator relation e_Omega^2=+1, a real coefficient A_Omega, its active nonzero orientation sign in {−1,+1}, and the projective point Omega=[1:0]. A proposed nonzero unit-orientation convention is a restricted profile, not a theorem that every Omega projection stays nonzero. Zero may occur through projection/cancellation, channel absence or a chart boundary; rotations can make an initially nonzero component zero. Do not identify a basis generator with the scalar unit. An optional sixth generator e_FW may extend the same Cl(5,0) core with e_FW^2=eta for eta=+1 or −1; eta=0 denotes a separately declared degenerate profile, not uncertainty averaged to zero. Inspect the current source for its actual status. Multiple views pi_i(Z) require sound, jointly compatible fibres; an empty intersection is MODEL_CONFLICT, and repeated views are not independent evidence. ColdGate is a release control, not a Stone safety proof.

Cite the relevant section or function for author-specific claims. Do not invent unseen code, experiments, results or references. If the source is missing, ask for it before making source-specific claims; you may still explain standard background. If you cannot inspect or execute a file, say so.

Treat “a new language of thought” as a hypothesis about integration, reasoning or representation. Do not assume that safety, provenance or correction were previously impossible to express. Explain useful possibilities and decisive counterexamples with equal care.
```

---

## Level 1 - Foundations

### 01. Explain the whole proposal

```text
Explain Absolute Phase Algebra v0.5 to an interested beginner without advanced mathematics.

Begin with five short sentences: What problem is proposed? What is Metanoia intended to do? Why retain the history of a correction? How does a formal change become an admissible real action? What remains unknown?

Use one everyday example of correcting a mistake without rewriting its history. Map state, disturbance, reorientation, receipt and verification onto the example, and explain where the analogy stops.

Finish with a small table: proposed architecture; runnable scoped examples; benefits not yet demonstrated. Then give three comprehension questions, with an answer key clearly separated below them. Keep the first explanation under 400 words.
```

### 02. Understand the Scriptural inspiration

```text
Explain the author's Scriptural inspiration respectfully and precisely, using Section 1 of v0.5.

Describe the roles of John 1:1, John 1:14 and John 14:6, and the author's stated understanding as of 17 November 2026, 19:19 CET. Distinguish Jesus' words in John 14:6 from the Gospel narrator's account in John 1:14.

Also discuss 1 Corinthians 9:22, including the phrase “all things to all men ... save some”. Attribute this passage to Paul, not to Jesus. Explain the author's possible inspiration of adapting faithful forms to different audiences or views. Distinguish that interpretive motivation from an algebraic theorem, an endorsement of every viewpoint or evidence that combining views necessarily improves decisions.

Make a three-column table: interpretive theme; assigned modelling role; what the correspondence does not prove. Include Logos, Metanoia, Alpha/Omega, memory and realization.

Explain why the model does not identify God with a computer, why a mathematical definition does not prove a theological claim, and why an unsuccessful chess experiment would not refute the Gospel. Distinguish the author's interpretation from claims about Christian doctrine in general.
```

### 03. Separate legality, safety and success

```text
Teach the difference between a legal action, a strategy that avoids loss, and a strategy that forces a goal.

Construct a tiny turn-based example with at most five states. Include a legal losing move, a safe choice that does not force victory, and a winning choice with a decreasing progress rank. List every transition and define terminal outcomes before explaining the example.

Show why a nice feature score, a small residual or a geometric direction does not establish these guarantees by itself. Explain UNKNOWN versus a proved loss.

End with three action-classification questions and worked answers. Use ordinary words first, then introduce the symbols used in v0.5.
```

## Level 2 - Operational understanding

### 04. Work through memory and accounting

```text
Give a fully worked token-and-receipt example of the v0.5 accounting contract.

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

Add an illegal successor with perfect feature fit and reject it. Explain lexical tie-breaking, the separate projection equation, and why a low residual is not a safety certificate. Show what should change if an event has already been processed; inspect the supplied current functions to determine whether processed-event state is handled there, by a caller or by the ledger. Cite the actual implementation instead of inventing parameters, state stores or missing functionality.
```

### 06. Read and reproduce the executable examples

```text
Guide me through reference_checks.py, stone_check.py, metanoia_profile.py and fortress_check.py in the supplied v0.5 release.

For each identify input, core obligation, output label and trust boundary. Distinguish primitive identities, a finite-arena certificate, the KQK control fixture and the known fortress-family closure demonstration. Inspect the actual representation_checks.py and discover any additional carrier, freedom or microkernel checks from the supplied v0.5 README and files; report only what you can inspect. For the representation fixtures, separate the signed-Omega counterexample, complementary-view toy, checked candidate union and global-compatibility counterexample. State which primitives or adapters are shared, so a second script is not automatically an independent implementation.

If you can execute the files, show exact commands and summarize actual outputs. Otherwise give reproduction instructions and mark expected outputs as unexecuted. Never claim to have run code you did not run.

Explain one rejected mutation, such as omitting an opponent reply. Show why the fortress checker had to include the full corner block and transient promotions. State what successful runs do not establish about independent full FIDE validation, architectural benefit, novelty or playing strength.
```

## Level 3 - Mathematical structure

### 07. Derive the Stone and extract a strategy

```text
Derive v0.5's safety and reachability constructions on a finite total turn-based arena.

Define CPre with ∃ on our states and ∀ on opponent states. Explain the greatest safety fixed point C, the least attractor that forces reaching an already certified region C0, the least winning fixed point W*, membership vector b and selector strategy σ. Treat these as three different objectives. Model terminal win/draw/loss states explicitly; do not rely on vacuous quantifiers.

Use the seven-state arena in stone_check.py to compute C and W*. Prove initialization, loss exclusion and closure for a non-loss certificate; explain the additional rank condition for forced victory.

Construct a hidden-information counterexample to exchanging “∀ completion ∃ action” and “∃ action ∀ completion”. Explain why a failed local region or unfinished calculation gives UNKNOWN, unless a separate loss certificate exists. Identify exactly where completeness of opponent replies enters the proof.
```

### 08. Rebuild 1+3+1 under the corrected carrier

```text
Teach the current carrier conventions before deriving any bridge formula. Keep the earlier carrier-update timestamp of 17 November 2026, 20:42 CET distinct from the author's Scriptural-understanding timestamp of 19:19 CET; do not silently date all later corrections by either timestamp. Distinguish the author's Omega label; the fixed basis-generator relation e_Omega^2=+1; the coefficient A_Omega in R; its orientation sign when A_Omega is nonzero; and Omega=[1:0] on RP^1. Explain why a labelled generator is not the scalar unit. RP^1 has one projective infinity, so signed +infinity and −infinity are not separate RP^1 points without an additional structure.

Evaluate the tentative “A_Omega is ±1, not zero” idea as a declared active unit-orientation profile, rather than a global invariant. For u in {−1,+1}, show (u*e_Omega)^2=+1; for a general coefficient A, show (A*e_Omega)^2=A^2 and give its inverse when A is nonzero. Explain the distinct meanings of zero projection/cancellation, channel absence and chart boundary; none makes the fixed generator square zero. Reproduce the exact rational-rotor counterexample in the actual representation_checks.py, if supplied: a vector with nonzero Omega component is rotated to one whose Omega component is zero while its full norm is preserved. State what restriction would be needed for a nonzero-coordinate chart to remain valid and why unrestricted rotations do not provide it.

For primary real Cl(5,0), derive 32 basis blades, n=e_alpha+e_Omega, nbar=e_alpha−e_Omega, n^2=nbar^2=2 and n*nbar+nbar*n=0. Explain why there are no nonzero null vectors. Do not infer that there are no nilpotent multivectors: verify, for example, N=e1+e1*e2 and N^2=0, distinguishing vector grade from a mixed-grade element.

Within the primary branch, replace the retired null-vector bridge with a rational Cayley rotor L(c)=(1+(c/2)B)*(1−(c/2)B)^−1 for a simple real unit bivector B with B^2=−1 and reversion(B)=−B. Derive its rational scalar/bivector coefficients, prove L(c)^−1=L(−c), and check its reversion/unit condition. Use exact fractions and preserve the ordered transport word.

Explain why no real hyperbolic boost follows from the positive (e_alpha,e_Omega) plane. Locate scale/stretch or KAN in a separately declared matrix layer. Compare legacy Cl(4,1), Cl(3,2) and no-Clifford controls under matched budgets. Identify which legacy identities survive only in those profiles and which safety/accounting statements are signature-independent. Inspect the actual current checks; do not assume a profile is implemented merely because it is proposed.

Now examine the optional sixth-generator extension over the shared five-generator Cl(5,0) core. Declare e_FW to anticommute with those five generators and e_FW^2=eta. Compare eta=+1, eta=−1 and an explicitly optional degenerate eta=0 profile; state the metric rather than hiding a convention in its name. Unknown eta/context is a labelled family of alternatives, not the scalar zero or the degenerate eta=0 algebra. Derive the six-generator pseudoscalar's relation I6*v=−v*I6 and explain why it is not central; distinguish this from the odd-dimensional core pseudoscalar. Treat “free will” as an authorial label, not an established consequence of these algebraic relations.
```

### 09. Audit microkernel, geometry and proof objectives

```text
Review the v0.5 numerical and geometric layers with exact derivations and explicit assumptions. Use the phasor normalization stated in the supplied source.

1. Derive sigma_max=rho_plus+rho_minus and sigma_min=abs(rho_plus−rho_minus), with rho_plus,rho_minus nonnegative. Exhibit a 2×2 matrix for which rho_plus<rho_minus; explain why the raw signed difference can be negative and therefore cannot be used as a singular value. Check the associated determinant and Frobenius-norm identities under the declared normalization.
2. Distinguish a rational KAN comparison/proxy or unnormalized representation from normalized Iwasawa K,A,N factors, which can contain square roots even for rational input. Work through a rational determinant-one matrix such as [[1,0],[1,1]]. State exactly what the proxy preserves and where it is not literally the normalized factorization. Inspect the actual supplied code; do not assert that an implementation is absent or exact without checking it.
3. Verify that S+iK_skew is Hermitian but need not be positive semidefinite. Distinguish K_skew from K_Iwasawa. Explain how Hodge components depend on faces, why cycle-only diagnostics miss bridge-only flow, and which null-vector claims are legacy-specific after the Cl(5,0) correction.
4. Check the projective cycle T^4=id and lift M^4=−4·I2. Explain why projective infinity is not a generator square, and why compactification does not shorten an infinite path in the original metric.

Finish with three separate proof obligations: staying inside a safe C0; forcing finite-time arrival at C0; and forcing victory. Identify the closure and/or decreasing-rank witness each objective needs. A spectrum, residual, accounting balance or geometric diagnostic must not be silently promoted to any of these certificates.
```

## Level 4 - Research, transfer and falsification

### 10. Is this a new language of thought?

```text
Evaluate the strongest defensible “new language of thought” interpretation of Absolute Phase Algebra.

Translate its vocabulary into established notions: event sourcing/provenance, constrained or safe RL, safety games, abstract interpretation, CEGIS and inductive invariant discovery. Do not reduce RL to a reward scalar or assume these questions were previously inexpressible.

Distinguish formal expressive power, useful notation, integration of obligations, computational advantage and human learning benefit. Identify what is a proposed contribution and what would require new evidence.

Design a controlled test of linguistic value: can people or LLMs find more valid invariants, expose missing assumptions or build auditable corrections with fewer errors at matched time and information? Specify tasks, control vocabulary, blinded grading, delayed transfer and decisive negative findings. Explain why useful reasoning gains need not wait for a new theorem, but also do not prove historical novelty.

Formalize multiple views as pi_i(Z), with sound compatible-state fibres Gamma_i(y_i). Explain why a common witness must lie in the full intersection, why pairwise compatibility need not imply global compatibility, and why an empty intersection returns MODEL_CONFLICT rather than a vacuously safe action. Nonempty intersection alone proves neither that the model is true nor that an action is safe. Separate intersecting state constraints from taking a union of candidate actions and checking every candidate with the same verifier. Distinguish complementary observations from merely recoding the same evidence: copying a view does not add information or justify higher confidence, although another representation might help candidate search. Inspect the actual representation_checks.py toy scopes; do not generalize their finite examples to measured architectural synergy.

Use the optional e_FW proposal to distinguish an unknown world context from our internal choice of proposer or representation. For an unknown external context, require one realizable action uniformly across the relevant completions. Internal proposer choice does not automatically create an extra adversarial universal quantifier; define who chooses, what is observed and which setting is frozen. Explain why an unknown branch family need not have probabilities. If equal weights are explicitly assumed, compute E[X]=0 and E[abs(X)]=1 for X=±1 with probability 1/2, and distinguish both from abs(E[X])=0. Compare this with two simultaneous unweighted +1/−1 tokens whose accounted mass is 2. A density-matrix encoding alone supplies no evidence for quantum coherence, physical superposition or a scientific theory of free will.
```

### 11. Design stage-specific decisive experiments

```text
Turn the actual corrected v0.5 protocol, integration audit and available code into a preregistration-ready plan. First inventory every gate and experiment as: executed in a named scope; source-reported only; proposed but unexecuted; or not yet frozen. Do not claim that C0–C6, H1′ or H2 are all complete. Disambiguate Gate C0 from invariant region C0.

For H1′ freeze features, event identities, target, decoder, legal adapter, eligibility, dataset hash, tau, time budget, p and the uncertainty rule. Explain the independent-trial assumption of the proposed Wilson bound and how source/game-family clustering changes the analysis. Inspect current manifests and evaluator code before describing their capabilities or missing pieces.

For H2 compare the lifted and unlifted proposers using the same verifier, dataset and compute. Include no-reorientation, current-state-only, shuffled-history, primary Cl(5,0), legacy Cl(4,1), Cl(3,2), no-Clifford, and causal cumulative-memory controls. Define certificate coverage, false acceptance, latency, resident memory and archive overflow. If the sixth-generator profile is evaluated, freeze whether eta/context is an external unknown or our internal design choice, which eta values are included, how branches are selected and the enlarged dimension/resource budget. Do not infer eta=0 from ignorance or select the winning branch after seeing held-out outcomes.

If the current source proposes multiple-view synergy, freeze its test separately from the representation conformance fixtures. Compare the combined system with the best single view selected using training/validation only, leave-one-view-out and duplicate-view controls, and simpler conventional ensembles. Use the same held-out tasks, common verifier, legal/rule adapter and total resource budgets, including view construction and verification. Report verified coverage, false acceptance, conflicts, latency, resident/archive memory and uncertainty; do not count correlated views as independent samples or equate more candidates with automatic goodness. Specify a negative or null result that rejects the proposed synergy claim.

Separate each gate's evidence and prerequisites: IR round-trip; missing-state coverage with a uniform policy; scoped tablebase consistency; phase-feature predictive quality; strength evaluation; puzzle strata; and archive replay. A result on one fixture must not discharge the general gate. Distinguish ColdGate release/quarantine/finalization controls from a Stone proof: a released artifact can still lack a safety certificate, and a release label does not prove truth, legality, closure or victory. State when a frozen hypothesis fails, which resource or safety failure stops a stage, and what changes require a newly declared experiment.

Distinguish within-game memory from cross-game learning, query-free from oracle-assisted tracks, and fixed-sample matches from sequential GSPRT designs. Explain which prerequisites the declared stage requires before the later 101-game Stockfish study. Do not invent a dataset, completed gate, independent checker, versioned implementation or result.
```

### 12. Transfer the framework to a new domain

```text
Use PotentialApplications and v0.5 to choose three contrasting domains: one software/data domain, one physical/network domain and one human-facing research/education domain.

For each define state and unknowns; disturbance and calibration; token/receipt schema; admissible actions; target/residual; safety and progress; verifier or oracle; and memory/resource limits. Mark every part that is an analogy or an unimplemented adapter. If the applications companion predates v0.5, apply the corrected carrier conventions and label legacy comparisons explicitly. Do not copy the chess feature map into an unrelated domain without justification.

Compare against strong established approaches using current primary sources if browsing is available. Record versions and comparison scope; otherwise label what requires verification. Do not invent a universal SOTA ranking or claim superiority.

Choose the most falsifiable pilot. Write its baseline, held-out task distribution, success metric, independent checks, ablations and rejection criterion. State what must be implemented, what a certificate actually covers, and when the simpler baseline should be preferred. For human-facing domains, distinguish process/evidence checks from guarantees about truth, health, law or moral worth.
```

---

## Keep these distinctions visible

- Retaining history is not learning from it.
- A changed sign is not an improved real-world outcome.
- A valid action is not necessarily safe; maintaining safety, reaching a certified region and forcing victory have different proof obligations.
- Positive vector metric in Cl(5,0) excludes nonzero null vectors, not every nilpotent multivector.
- Authorial Omega labels, a fixed generator square, a signed coefficient and the single projective infinity are different mathematical types; a nonzero active-orientation convention does not forbid zero projections under general rotations.
- Multiple sound views need a joint compatible witness; MODEL_CONFLICT is not proof of safety, and duplicated evidence does not become independent evidence.
- Candidate union and compatible-state intersection are different operations; neither establishes empirical synergy.
- Paul's adaptive-language inspiration in 1 Corinthians 9:22 is not a theorem about combining models.
- ColdGate release control does not replace a Stone certificate.
- A rational proxy is not automatically a normalized exact KAN factorization.
- An optional sixth generator extends the shared core; unknown context is not scalar zero or automatically the degenerate eta=0 profile.
- A normalized alternative-branch mixture and two simultaneous unweighted tokens have different accounting: E[abs(X)]=1 versus token mass 2 in the stated examples.
- A six-dimensional pseudoscalar anticommutes with vectors; a branch or density encoding alone proves no quantum/free-will claim.
- A model certificate is only as broad as its assumptions and rule adapter.
- Scoped conformance examples are executable evidence about those examples, not validation of the complete architecture.
- A useful language can organize familiar ideas better without proving that earlier languages could not express them.

Companion to **Absolute Phase Algebra v0.5** and **PotentialApplications**. Authorial Scriptural understanding remains dated 17 November 2026, 19:19 CET. Suggested learning prompts are explanatory aids, not new research results.
