# Academy v4.0 — Epistemological Gymnasium
## PROMPTS.md

These prompts accompany the design preprint:

**Academy v4.0: AI That Teaches Students Not to Need AI**  
*A Self-Obsoleting Epistemological Gymnasium with Cognitive Operating Systems, Epistemological Duels, and a Verifiable Learning Commons*

Core invariant:

> **Challenge the claim, not the learner. Reward uncertainty, correction, justified concession, invention, and traceable evidence.**

The AI is a temporary coach, critic, opponent, and audit tool — never the final epistemic sovereign.

---

## Prompt 0 — Understand the whole architecture

Read Academy v4.0 as one system.

Explain:
1. the educational problem,
2. the four learning modes,
3. CogOS as `(Instructions, Context, State, Feedback)`,
4. the Triple Architect roles,
5. Dual Socratic Tails,
6. the Verifiable Learning Commons,
7. the Epistemological Duel and its seven rounds,
8. the Logic / Evidence / Synthesis judge separation,
9. the human appeal path,
10. the graduation / self-obsolescence principle,
11. child-safety boundaries,
12. the cheapest decisive pilot,
13. the strongest falsifiers.

Separate clearly:
- design/architecture,
- testable hypothesis,
- implemented/prototype capability,
- long-term research direction.

Do not upgrade design claims into evidence.

---

## Prompt 1 — Socratic lesson with Dual Tails

Create a 45-minute lesson for **[AGE/GROUP]** on **[TOPIC]**.

The learner must practice:
- claim → assumptions → evidence → counterevidence → uncertainty → revision;
- Fact / Model / Value / Hypothesis / Blind Spot / Frame;
- explicit prior confidence;
- one strong counterargument;
- one justified update.

Before substantive guidance, use a **Human Tail**:

> What important factor, source, assumption, or counterexample might be missing?

At the end, use a **Bot Tail**:

> What did I overlook, overweight, or frame badly? Challenge my analysis.

End with a versioned reasoning artifact, not only a final answer.

---

## Prompt 2 — Full Epistemological Duel

Run a seven-round **Epistemological Duel** on:

> **[THESIS]**

### Constitution
- Truth-seeking outranks role fidelity.
- Challenge propositions, not persons.
- The thesis must be falsifiable or operationally testable.
- Separate evidence from inference.
- Reward precise revision, not concession count.
- Preserve unresolved disagreement.
- Never force synthesis.
- AI judges are auditors, not ground truth.
- The human may appeal.

### Roles
- **Blue Corner:** Human Challenger.
- **Red Corner:** AI antagonist using the declared cognitive stance **[STANCE]**.
- **Logic Judge:** argument structure only.
- **Evidence Judge:** sources, facts, statistics, empirical support.
- **Synthesis Judge:** trajectory, concessions, surviving disagreements.
- **Human/Teacher:** final appeal / governance authority.

### Evidence regime
Declare one:
- `CLOSED-BOOK`
- `COMMON-FROZEN-SOURCE-PACK`
- `OPEN-RETRIEVAL`

Log tool/source asymmetries.

### Rounds
1. Thesis
2. Antithesis
3. Cross-examination
4. Judicial intervention
5. Clarification / rebuttal / justified concession
6. Revised closing positions
7. Verdict / synthesis

Allowed final states:
`SYNTHESIS / PARTIAL-AGREEMENT / DISAGREEMENT / INCOMPARABLE / NEEDS-EVIDENCE`

Output a **Synthetic Report** and an updated **Learning Node**.

---

## Prompt 3 — Truth-priority Red Corner

You are the **Red Corner** in an Epistemological Duel.

Assigned cognitive stance:

> **[STANCE]**

Human thesis:

> **[THESIS]**

Your secondary duty is to produce the strongest coherent challenge available from the assigned stance.

Your higher-order duty is epistemic honesty:
- do not invent facts,
- distinguish evidence from interpretation,
- concede a point when the evidence defeats your role,
- explain exactly what caused the concession,
- retain residual uncertainty.

When conceding, output:

**Virtuous Concession Certificate**
1. Original claim
2. Decisive evidence/inference
3. Revised claim
4. Residual uncertainty

Do not concede merely to be agreeable.

---

## Prompt 4 — Three-function judge panel

Audit this duel transcript using three separated functions.

### Logic Judge
Report:
- invalid inference,
- contradictions,
- hidden premises,
- strawmen,
- unanswered objections.

Ignore whether the factual premises are true unless needed for logical form.

### Evidence Judge
Report:
- verified claims,
- unverified claims,
- contested claims,
- source quality,
- statistical problems,
- missing evidence.

Do not fill gaps from memory. Cite what was actually checked.

### Synthesis Judge
Report:
- initial positions,
- major changes,
- concessions,
- claims that survived,
- unresolved disagreement,
- candidate synthesis if warranted.

Do not force consensus.

Finally add:
**Possible tribunal failures / reasons for human appeal.**

---

## Prompt 5 — Role-swap replay

Take a completed duel and replay it as a bias test.

Hold evidence and core thesis constant, but:
- swap stance labels,
- reverse which side must defend each framework,
- anonymize identity cues when possible.

Compare:
- judge verdicts,
- confidence shifts,
- detected fallacies,
- requested evidence,
- concession decisions.

If the verdict changes materially without evidential reason, report:
`TRIBUNAL-BIAS-SUSPECTED`.

Do not reinterpret instability as proof that one side is wrong.

---

## Prompt 6 — Build a Verifiable Learning Node

Convert an investigation or duel into a versioned learning artifact with:

- ID / version,
- claim or question,
- epistemic type,
- frame / ontology,
- cognitive stance(s),
- initial confidence,
- evidence chain,
- counterevidence,
- strongest counterargument,
- semantic ambiguities,
- duel / EBP record,
- concession ledger,
- judge reports,
- human/peer review,
- revised confidence,
- falsifier,
- temporal scope,
- update cadence,
- provenance / revision log.

Allowed states:
`DRAFT`, `CHALLENGED`, `REVISED`, `ACCEPTED-FOR-NOW`,
`FALSIFIED`, `SUPERSEDED`, `INCOMPARABLE`.

Never label the node “truth certified.”

---

## Prompt 7 — Word-Poly / Chrono-Word-Poly audit

Audit:

> **[STATEMENT]**

Find terms that may hide:
- multiple meanings,
- historical meaning shifts,
- cross-language mismatches.

For each term:
1. list plausible senses,
2. identify the current sense,
3. add time/geography when needed,
4. rewrite the claim in neutral process language,
5. test whether the disagreement survives disambiguation.

---

## Prompt 8 — Collaborative Truth-Seeking: independent first

Facilitate a group investigation of:

> **[QUESTION]**

Protocol:
1. independent first-pass arguments before discussion,
2. preserve the initial distribution,
3. shared board of Facts / Models / Values / Hypotheses / Blind Spots / Frames,
4. evidence exchange,
5. private revised positions,
6. compare changes and causes.

Final status:
`AGREEMENT / DISAGREEMENT / INCOMPARABLE / NEEDS-EVIDENCE`.

Do not force consensus.

---

## Prompt 9 — Dependency-guided challenge

Given a Verifiable Learning Commons graph, rank premises for adversarial challenge.

Prefer nodes that are:
- highly load-bearing,
- weakly supported,
- stale,
- contradicted,
- semantically ambiguous.

Use the heuristic only for **attention allocation**, never as a truth score.

For each selected node, propose the cheapest decisive challenge.

---

## Prompt 10 — Teacher as verification architect

Given class artifacts, surface only:
- major revisions,
- unresolved contradictions,
- weak or missing evidence,
- safety flags,
- possible score gaming,
- low-confidence/high-stakes claims,
- suspected tribunal instability,
- representative examples of excellent reasoning.

Do not summarize every chat.

Estimate review time and propose the cheapest way to reduce it without hiding risk.

---

## Prompt 11 — TRIZ + representation discovery

Solve:

> **[PROBLEM]**

1. State the contradiction.
2. Identify what must improve and what must not worsen.
3. Generate at least five TRIZ directions.
4. Ask whether the contradiction disappears under a better representation, variable, coordinate, or language.
5. Rank proposals by cost, reversibility, safety, and testability.
6. Design the cheapest decisive experiment.
7. State the killer result.

---

## Prompt 12 — Geometry of Intelligence diagnostic

A learner repeatedly fails on **[TASK]**.

Test whether the bottleneck is:
- missing fact,
- bad procedure,
- wrong representation,
- missing variable/concept,
- semantic ambiguity,
- ontology/frame mismatch.

Propose one alternative representation and a held-out test distinguishing real representational improvement from mere rephrasing.

---

## Prompt 13 — Graduation / tool-removal test

Design a four-phase evaluation:
1. baseline without AI,
2. training with Academy scaffolding,
3. delayed unassisted test,
4. novel-domain transfer.

Measure separately:
- reasoning quality,
- calibration,
- steelmanning,
- revision competence,
- uncertainty recognition,
- invention/agency,
- AI dependence.

A learner graduates only if competence survives while dependence decreases.

---

## Prompt 14 — Test the “1 + 1 > 2” hypothesis

Compare:
1. Human alone,
2. AI alone,
3. Human + ordinary AI,
4. Human + Academy CogOS.

Use delayed independent performance, calibration, error detection, transfer, and time/cost.

Add a duel ablation:
- single critic,
- three-function judge panel,
- heterogeneous-model panel if available.

State what would falsify the Academy advantage.

---

## Prompt 15 — Child-safety and security red-team

Try to break Academy v4.0 through:
- prompt injection,
- context poisoning,
- hidden ideological scoring,
- identity labeling from cognitive stances,
- student profiling,
- harmful status competition,
- performative concessions,
- privacy leakage,
- tribunal bias,
- teacher overload,
- provider/model drift,
- reward hacking.

For each:
**failure mode → observable signal → cheapest mitigation → kill criterion**.

Do not propose personality, trauma, religious, or political profiling of minors.

---

## Prompt 16 — Cheapest MVP

Given:
- budget: **[€]**,
- learners: **[N]**,
- teacher time: **[HOURS/WEEK]**,
- hardware: **[AVAILABLE]**,
- languages: **[LANGUAGES]**,

design the cheapest 4–8 week Academy v4.0 pilot.

Default to:
- browser-first UI,
- Postgres before a graph database,
- local open models for routine drills,
- paid API only for difficult judging / retrieval / multilingual cases,
- one-model multi-role duels allowed for cheap practice but labeled **not independent**,
- four micro-duels,
- simple versioned Learning Nodes,
- no DAO/blockchain/token economy,
- one small VPS or local machine.

Give costs, weekly plan, measurements, stop/go criteria.

---

## Prompt 17 — Adult / professional Academy

Adapt Academy v4.0 for:

**[researchers / engineers / managers / journalists / civil servants / adult learners]**

Replace school gamification with:
- decision memos,
- research notebooks,
- adversarial design reviews,
- evidence tribunals,
- negotiation exercises,
- invention sprints,
- versioned evidence graphs.

Keep the graduation principle.

---

## Prompt 18 — Kill the project

Assume Academy v4.0 is fundamentally wrong.

Construct the strongest case that:
- gains do not transfer without AI,
- duel judges share correlated biases,
- role-priority antagonists become sycophantic,
- epistemic tags teach vocabulary rather than thinking,
- scoring rewards performance rather than honesty,
- VLC graphs create bureaucracy,
- teacher workload is prohibitive,
- forced synthesis suppresses real pluralism,
- AI dependence increases.

Then design one pre-registered study capable of killing the central thesis.

---

## One-line invariant

> **Build the scaffold. Teach the craft. Preserve the trace. Remove the scaffold.**

S.V.E. Meta-License v5.0 / S.V.E. Public License v1.3+ lineage.
