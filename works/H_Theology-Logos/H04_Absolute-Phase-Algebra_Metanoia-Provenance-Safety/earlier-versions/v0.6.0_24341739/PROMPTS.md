# PROMPTS

**Absolute Phase Algebra v0.6 - a learning route in 12 prompts**  
**3 prompts per level × 4 levels:** foundations → operation → mathematics → research.

The prompts are written in English so they can accompany the English preprint. Ask the LLM to answer in your preferred language. You do not need to understand all the notation before starting Level 1.

## How to use

1. Attach the v0.6 preprint or its Markdown. For code questions also attach its README and source archive. For Prompt 12 add the current PotentialApplications companion, if available. Also attach the v0.6 correction note or integration audit when comparing older versions.
2. Paste the shared context below once, then use one numbered prompt at a time. Say what you already know: for example, “no advanced mathematics”, “data engineer” or “mathematician”.
3. Ask for one example before adding abstraction. If you get lost, ask the LLM to explain the last step using a smaller example.
4. Compare answers with the source. LLM fluency is not proof, and a predicted program output is not an executed result.

**Suggested routes:** first overview: 01–03; practical understanding: 04–06; mathematics: 07–09; research and applications: 10–12. You can stop after any level.

## Shared context - paste once

```text
Use the supplied Absolute Phase Algebra v0.6 manuscript, README and relevant source files as primary context. Answer in my preferred language and adapt to my stated background. Define unfamiliar terms before using them.

Distinguish: authorial interpretation; proposed definition; established mathematics; scoped SPEC-CONFORMANCE or certificate demonstration; open architectural hypothesis. The complete intended Metanoia architecture remains NOT IMPLEMENTED; its empirical benefits and H1′/H2/H3 outcomes remain unknown. Supplied finite fixtures are scoped implementations, not the complete architecture. Earlier Phase Algebra results do not validate it. Older Adam-Chess measurements remain source-reported unless the supplied current code independently reproduces their stated scope.

Use one declared primary nine-generator carrier Cl(8,1), with metric (−1,+1,+1,+1,+1,+1,+1,+1,+1) in this order: minus_Omega; left_1,left_2,left_3; Alpha; right_1,right_2,right_3; plus_Omega. Its 512-dimensional algebra includes mixed-wing products. The left Cl(4,1) and right Cl(5,0) wings are embedded subalgebras sharing span_R{1,Alpha}; they are not alternative primary realities. Earlier six-generator controls are selected embedded subspaces, not a tenth independent generator or an unknown global signature. Inspect the actual embedding maps and current status.

Keep different types distinct: a coefficient and its active orientation; a generator and its fixed square; Alpha at angle theta=0; the generator relation Alpha^2=1; the external realization gate delta in {0,1}; and an external orbit-class label. The algebra is already unital. Its scalar zero and one remain different. The zero homogeneous pair is not a projective point; affine coordinate zero is the valid point [0:1]. The oriented S^1 cover distinguishes angles +pi/2 and −pi/2, whereas RP^1 identifies their single infinity. A nonzero Omega-coordinate chart is not preserved by every rotation. Multiple views pi_i(Z) require sound, jointly compatible fibres; an empty intersection is MODEL_CONFLICT, and repeated views are not independent evidence. ColdGate is release control, not a Stone safety proof.

Metanoia remains central: a realized correction must retain unique token ownership, conserved accounted mass and reconstructible receipts within its declared scope. Quarantining an inactive candidate or memory channel is not PROVED_LOSS. Finite storage cannot preserve an unbounded lossless history forever without a declared external/archive contract or resource stop. Interpretations involving God as beyond the model's space, or Gehenna as a metaphor, are authorial theology, not computational registers, physical results or classifications of people. The choice of nine primary generators is an epistemic modelling commitment, not proof that reality has exactly nine dimensions.

Cite the relevant section or function for author-specific claims. Do not invent unseen code, experiments, results or references. If the source is missing, ask for it before making source-specific claims; you may still explain standard background. If you cannot inspect or execute a file, say so.

Treat “a new language of thought” as a hypothesis about integration, reasoning or representation. Do not assume that safety, provenance or correction were previously impossible to express. Explain useful possibilities and decisive counterexamples with equal care.
```

---

## Level 1 - Foundations

### 01. Explain the whole proposal

```text
Explain Absolute Phase Algebra v0.6 to an interested beginner without advanced mathematics.

Begin with five short sentences: What problem is proposed? What is Metanoia intended to do? Why retain the history of a correction? How does a formal change become an admissible real action? What remains unknown?

Use one everyday example of correcting a mistake without rewriting its history. Map state, disturbance, reorientation, receipt and verification onto the example, and explain where the analogy stops.

Finish with a small table: proposed architecture; runnable scoped examples; benefits not yet demonstrated. Then give three comprehension questions, with an answer key clearly separated below them. Keep the first explanation under 400 words.
```

### 02. Understand the Scriptural inspiration

```text
Explain the author's Scriptural inspiration respectfully and precisely, using Section 1 of v0.6.

Describe the roles of John 1:1, John 1:14 and John 14:6, and the author's stated understanding as of 17 November 2026, 19:19 CET. Distinguish Jesus' words in John 14:6 from the Gospel narrator's account in John 1:14.

Also discuss 1 Corinthians 9:22, including the phrase “all things to all men ... save some”. Attribute this passage to Paul, not to Jesus. Explain the author's possible inspiration of adapting faithful forms to different audiences or views. Distinguish that interpretive motivation from an algebraic theorem, an endorsement of every viewpoint or evidence that combining views necessarily improves decisions.

Make a three-column table: interpretive theme; assigned modelling role; what the correspondence does not prove. Include Logos, Metanoia, Alpha/Omega, memory and realization.

Explain why the model does not identify God with a computer or a ninth/tenth register. Treat God as beyond the model's space as an authorial interpretation, not an algebraic mechanism or empirical result. Explain why a mathematical definition does not prove a theological claim and an unsuccessful chess experiment would not refute the Gospel. If discussing the author's Gehenna metaphor, distinguish quarantine of a formal candidate from a claim about any person's fate or worth. The nine-generator choice expresses the author's present modelling perspective, not a demonstrated final ontology. Distinguish this interpretation from Christian doctrine in general.
```

### 03. Separate legality, safety and success

```text
Teach the difference between a legal action, a strategy that avoids loss, and a strategy that forces a goal.

Construct a tiny turn-based example with at most five states. Include a legal losing move, a safe choice that does not force victory, and a winning choice with a decreasing progress rank. List every transition and define terminal outcomes before explaining the example.

Show why a nice feature score, a small residual or a geometric direction does not establish these guarantees by itself. Explain UNKNOWN versus a proved loss.

End with three action-classification questions and worked answers. Use ordinary words first, then introduce the symbols used in v0.6.
```

## Level 2 - Operational understanding

### 04. Work through memory and accounting

```text
Give a fully worked token-and-receipt example of the v0.6 accounting contract.

Start with token −3 in channel x and token +4 in channel y. Reorient the first and route both into channel z. Show identities, signs, magnitudes, locations and receipts before and after. Count each unit of mass once.

Compute Eabs and the observed sum of squares: explain 7→7 versus 25→49. Separately show how +3 and −3 can project to zero while retaining accounted mass 6.

Demonstrate duplicate-credit rejection and reconstruction of the original signs. Then inspect boundary_time_checks.py: compare a realized Metanoia correction with quarantining active tokens into an inactive/archive location. Account for active and archived mass exactly once, retain receipts and distinguish disposition from deleting history. Explain why QUARANTINED with proof status UNKNOWN is not PROVED_LOSS and is not a legal chess action merely because a representation changed.

Distinguish a scalar total, a hash, a lossless journal and a learning mechanism. Specify the finite receipt/archive quota, replay contract and RESOURCE_LIMIT behavior. Do not promise lossless retention forever under a fixed finite budget. Explain why “absolute energy” is an accounting term here and does not imply a physical conservation law, constant storage or learning.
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
Guide me through reference_checks.py, stone_check.py, metanoia_profile.py and fortress_check.py in the supplied v0.6 release.

For each identify input, core obligation, output label and trust boundary. Distinguish primitive identities, a finite-arena certificate, the KQK control fixture and the known fortress-family closure demonstration. Inspect the actual unified_carrier_checks.py, boundary_time_checks.py and representation_checks.py; discover additional checks from the current README rather than inventing them. Distinguish current nine-carrier checks from retained historical profile fixtures. Explain the complete multiplication-table comparison, the actual associativity case set versus all 512^3 triples, wing embeddings, mixed products, boundary/time examples, signed-Omega counterexample, complementary views, candidate union and global-compatibility counterexample. State which primitives or adapters are shared and which oracle implementation is separately coded; a second script is not automatically independent validation of the full architecture.

If you can execute the files, show exact commands and summarize actual outputs. Otherwise give reproduction instructions and mark expected outputs as unexecuted. Never claim to have run code you did not run.

Explain one rejected mutation, such as omitting an opponent reply. Show why the fortress checker had to include the full corner block and transient promotions. State what successful runs do not establish about independent full FIDE validation, architectural benefit, novelty or playing strength.
```

## Level 3 - Mathematical structure

### 07. Derive the Stone and extract a strategy

```text
Derive v0.6's safety and reachability constructions on a finite total turn-based arena.

Define CPre with ∃ on our states and ∀ on opponent states. Explain the greatest safety fixed point C, the least attractor that forces reaching an already certified region C0, the least winning fixed point W*, membership vector b and selector strategy σ. Treat these as three different objectives. Model terminal win/draw/loss states explicitly; do not rely on vacuous quantifiers.

Use the seven-state arena in stone_check.py to compute C and W*. Prove initialization, loss exclusion and closure for a non-loss certificate; explain the additional rank condition for forced victory.

Construct a hidden-information counterexample to exchanging “∀ completion ∃ action” and “∃ action ∀ completion”. Explain why a failed local region or unfinished calculation gives UNKNOWN, unless a separate loss certificate exists. Identify exactly where completeness of opponent replies enters the proof.
```

### 08. Derive the single nine-generator carrier

```text
Reconstruct the v0.6 primary carrier from the supplied definition, rather than treating older signatures as alternative primary algebras. Use the ordered roles minus_Omega; left_1,left_2,left_3; Alpha; right_1,right_2,right_3; plus_Omega, with generator squares (−1,+1,+1,+1,+1,+1,+1,+1,+1). Explain the Cl(8,1) convention, derive 2^9=512 basis blades and the grade dimensions, and distinguish role names from scalar generator values.

Derive the embedded left Cl(4,1) and right Cl(5,0) wings and their intersection span_R{1,Alpha}. Explain why their linear sum has dimension 32+32−2=62, while products using both wings generate all 512 blades. Compute one mixed-wing product and a noncommuting left/right transport example; do not assume the wings commute because their labels differ.

On the left verify n=Alpha+minus_Omega and nbar=Alpha−minus_Omega are nonzero null vectors and n*nbar+nbar*n=4. Explain why the positive right wing has no nonzero null vectors, while the full indefinite carrier does. Distinguish this vector statement from mixed-grade nilpotents. Derive a left nilpotent bridge update and its inverse. On the right derive the rational Cayley rotor L(c)=(1+(c/2)B)*(1−(c/2)B)^−1 for a unit simple bivector B with B^2=−1. Check its rational coefficients, inverse/reversion, and an ordered mixed-wing word. Explain why preserved vector square does not imply preserved coordinate L1 or ledger mass.

Using the actual embedding maps, locate the earlier six-dimensional Cl(6,0), Cl(5,1) and explicitly degenerate Cl(5,0,1) controls as subalgebras of this same carrier. The restricted metric may be degenerate even though the ambient metric is nondegenerate. Do not add a tenth generator or replace ignorance by eta=0. A historical Cl(3,2) diagnostic is not automatically a real induced vector subspace of an ambient metric with only one negative direction. Explain which labels are historical controls and which embeddings the supplied code actually proves.

Derive that a six-dimensional pseudoscalar anticommutes with vectors of its subspace. Then derive I9^2=−1 and centrality of the full nine-dimensional pseudoscalar from the stated metric and odd dimension. I9 is a derived product, not an independent tenth generator, God or an external memory register.

Separate Alpha's angular label theta=0 from Alpha^2=1 and the external gate delta in {0,1}. Derive P_plus=(1+Alpha)/2 and P_minus=(1−Alpha)/2, checking orthogonal idempotents and explaining why they need not be central in the full carrier. Give the usual unitization formula for a genuinely nonunital algebra; explain why this Clifford algebra already has 1, so an Alpha realization boundary does not literally adjoin a unit and is not a polar decomposition. Inspect the actual checks and label precisely what is proved algebraically, checked on fixtures or still architectural.
```

### 09. Audit microkernel, geometry and proof objectives

```text
Review the v0.6 numerical and geometric layers with exact derivations and explicit assumptions. Use the phasor normalization stated in the supplied source.

1. Derive sigma_max=rho_plus+rho_minus and sigma_min=abs(rho_plus−rho_minus), with rho_plus,rho_minus nonnegative. Exhibit a 2×2 matrix for which rho_plus<rho_minus; explain why the raw signed difference can be negative and therefore cannot be used as a singular value. Check the associated determinant and Frobenius-norm identities under the declared normalization.
2. Distinguish a rational KAN comparison/proxy or unnormalized representation from normalized Iwasawa K,A,N factors, which can contain square roots even for rational input. Work through a rational determinant-one matrix such as [[1,0],[1,1]]. State exactly what the proxy preserves and where it is not literally the normalized factorization. Inspect the actual supplied code; do not assert that an implementation is absent or exact without checking it.
3. Verify that S+iK_skew is Hermitian but need not be positive semidefinite. Distinguish K_skew from K_Iwasawa. Explain how Hodge components depend on faces and why cycle-only diagnostics miss bridge-only flow. Separate null-vector identities valid in the left wing or full Cl(8,1) from the positive right wing, where no nonzero null vector exists.
4. Inspect boundary_time_checks.py and distinguish the oriented S^1 cover from RP^1. Explain why the angle-labelled endpoints +pi/2 and −pi/2 are distinct oriented rays but one RP^1 infinity. For M=[[1,−1],[1,1]], derive M^4=−4·I2 and M^8=16·I2, giving a four-point projective Cayley orbit and an eight-point oriented orbit. Distinguish affine zero [0:1], affine one [1:1], infinity [1:0], and the rejected homogeneous zero pair (0,0). An external orbit quotient may give these points one class without identifying the points or asserting scalar 0=1. Projective infinity is not a generator square, and compactification does not shorten an infinite path in the original metric.
5. Inspect the actual Alpha-gate fixture: explain delta=0 deferral, delta=1 with a matching domain-transition receipt, and rejection of missing/mismatched witnesses or the wrong interface. A successful toy transition is neither a general theorem about reality nor a chess safety certificate. Revisit a real coefficient A_Omega and active orientation sign ±1: preserve the distinction between the fixed generator square and a zero projection, absent channel or chart boundary. Reproduce the supplied rational-rotor counterexample to a global nonzero-coordinate invariant.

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

Use the historical free-will label and the currently embedded control subspaces to distinguish an unknown world context from our internal choice of proposer or representation. Do not reintroduce a tenth independent generator or a family of primary signatures. For an unknown external context, require one realizable action uniformly across the relevant completions. Internal proposer choice does not automatically create an extra adversarial universal quantifier; define who chooses, what is observed and which setting is frozen. Explain why an unknown branch family need not have probabilities. If equal weights are explicitly assumed, compute E[X]=0 and E[abs(X)]=1 for X=±1 with probability 1/2, and distinguish both from abs(E[X])=0. Compare this with two simultaneous unweighted +1/−1 tokens whose accounted mass is 2. A density-matrix encoding alone supplies no evidence for quantum coherence, physical superposition or a scientific theory of free will.
```

### 11. Design stage-specific decisive experiments

```text
Turn the actual corrected v0.6 protocol, integration audit and available code into a preregistration-ready plan. First inventory every gate and experiment as: executed in a named scope; source-reported only; proposed but unexecuted; or not yet frozen. Do not claim that C0–C6, H1′ or H2 are all complete. Disambiguate Gate C0 from invariant region C0.

For H1′ freeze features, event identities, target, decoder, legal adapter, eligibility, dataset hash, tau, time budget, p and the uncertainty rule. Explain the independent-trial assumption of the proposed Wilson bound and how source/game-family clustering changes the analysis. Inspect current manifests and evaluator code before describing their capabilities or missing pieces.

For H2 compare the lifted and unlifted proposers using the same verifier, dataset and total compute. Use the single primary Cl(8,1) carrier and declared ablations: left/right wings, embedded six-dimensional controls, no-reorientation, current-state-only, shuffled-history, no-Clifford and causal cumulative memory. Keep retained historical-signature comparisons explicitly separate from the current carrier. Freeze embedding maps, active supports, sparsity/bit-cost budgets and whether any selected context is externally unknown or an internal design choice. Do not infer a degenerate metric from ignorance, silently add a tenth generator or select the winning embedding after seeing held-out outcomes. Define certificate coverage, false acceptance, latency, resident memory and archive overflow.

If the current source proposes multiple-view synergy, freeze its test separately from the representation conformance fixtures. Compare the combined system with the best single view selected using training/validation only, leave-one-view-out and duplicate-view controls, and simpler conventional ensembles. Use the same held-out tasks, common verifier, legal/rule adapter and total resource budgets, including view construction and verification. Report verified coverage, false acceptance, conflicts, latency, resident/archive memory and uncertainty; do not count correlated views as independent samples or equate more candidates with automatic goodness. Specify a negative or null result that rejects the proposed synergy claim.

Separate each gate's evidence and prerequisites: IR round-trip; missing-state coverage with a uniform policy; scoped tablebase consistency; phase-feature predictive quality; strength evaluation; puzzle strata; and archive replay. A result on one fixture must not discharge the general gate. Distinguish ColdGate release/quarantine/finalization controls from a Stone proof: a released artifact can still lack a safety certificate, and a release label does not prove truth, legality, closure or victory. State when a frozen hypothesis fails, which resource or safety failure stops a stage, and what changes require a newly declared experiment.

Distinguish within-game memory from cross-game learning, query-free from oracle-assisted tracks, and fixed-sample matches from sequential GSPRT designs. Include explicit stop/quarantine rules and the receipt/archive capacity contract: quarantining an unfinished candidate is UNKNOWN, not a proved loss, and an unbounded lossless history needs growing/external storage or a resource stop. Explain which prerequisites the declared stage requires before the later 101-game Stockfish study. Do not invent a dataset, completed gate, independent checker, versioned implementation or result; scoped source conformance still does not implement or validate the full architecture.
```

### 12. Transfer the framework to a new domain

```text
Use PotentialApplications and v0.6 to choose three contrasting domains: one software/data domain, one physical/network domain and one human-facing research/education domain.

For each define state and unknowns; disturbance and calibration; token/receipt schema; admissible actions; target/residual; safety and progress; verifier or oracle; and memory/resource limits. Mark every part that is an analogy or an unimplemented adapter. If the applications companion predates v0.6, apply the corrected carrier conventions and label legacy comparisons explicitly. Do not copy the chess feature map into an unrelated domain without justification.

Compare against strong established approaches using current primary sources if browsing is available. Record versions and comparison scope; otherwise label what requires verification. Do not invent a universal SOTA ranking or claim superiority.

Choose the most falsifiable pilot. Write its baseline, held-out task distribution, success metric, independent checks, ablations and rejection criterion. State what must be implemented, what a certificate actually covers, and when the simpler baseline should be preferred. For human-facing domains, distinguish process/evidence checks from guarantees about truth, health, law or moral worth.
```

---

## Keep these distinctions visible

- Retaining history is not learning from it.
- A changed sign is not an improved real-world outcome.
- A valid action is not necessarily safe; maintaining safety, reaching a certified region and forcing victory have different proof obligations.
- One primary Cl(8,1) contains both embedded wings; their 62-dimensional linear sum is smaller than the 512-dimensional algebra generated by mixed products.
- The positive right Cl(5,0) wing has no nonzero null vectors; the full Cl(8,1) does, and mixed-grade nilpotence is a separate question.
- Authorial Omega labels, a fixed generator square, a signed coefficient and the single projective infinity are different mathematical types; a nonzero active-orientation convention does not forbid zero projections under general rotations.
- Multiple sound views need a joint compatible witness; MODEL_CONFLICT is not proof of safety, and duplicated evidence does not become independent evidence.
- Candidate union and compatible-state intersection are different operations; neither establishes empirical synergy.
- Paul's adaptive-language inspiration in 1 Corinthians 9:22 is not a theorem about combining models.
- ColdGate release control does not replace a Stone certificate.
- A rational proxy is not automatically a normalized exact KAN factorization.
- Earlier six-dimensional controls are embedded subspaces of the fixed nine-generator carrier; unknown context is not scalar zero, a degenerate metric or a tenth generator.
- A normalized alternative-branch mixture and two simultaneous unweighted tokens have different accounting: E[abs(X)]=1 versus token mass 2 in the stated examples.
- A six-dimensional pseudoscalar anticommutes with its vectors, whereas derived I9 is central with square −1; neither is an extra generator or God.
- Alpha at theta=0, Alpha^2=1, an external binary realization gate and an orbit-class label have different types. The algebra is already unital.
- Oriented opposite infinities are distinct; RP^1 has one infinity. A homogeneous zero pair is invalid, while affine zero is a valid point. No quotient asserts scalar 0=1.
- Quarantine preserves scoped receipts/accounted mass; it is not PROVED_LOSS or a classification of a person. Finite storage needs an explicit capacity/stop contract.
- A branch or density encoding alone proves no quantum/free-will claim; nine generators do not establish a final ontology.
- A model certificate is only as broad as its assumptions and rule adapter.
- Scoped conformance examples are executable evidence about those examples, not validation of the complete architecture.
- A useful language can organize familiar ideas better without proving that earlier languages could not express them.

Companion to **Absolute Phase Algebra v0.6** and **PotentialApplications**. Authorial Scriptural understanding remains dated 17 November 2026, 19:19 CET. Suggested learning prompts are explanatory aids, not new research results.
