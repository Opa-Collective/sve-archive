# Academy v3.0 — Epistemological Gymnasium
## PROMPTS.md

These prompts accompany the design preprint **Academy v3.0: AI That Teaches Students Not to Need AI**.

Core rule: **challenge the claim, not the learner**. The AI is a temporary coach, critic, and tool — never the final judge.

---

## Prompt 0 — Understand the whole architecture

Read the Academy v3.0 preprint as one system.

Explain:
1. the educational problem,
2. the four learning modes,
3. CogOS as `(Instructions, Context, State, Feedback)`,
4. the Triple Architect roles,
5. Dual Socratic Tails,
6. the Verifiable Learning Commons and its relation to S.V.E. XI / VKB,
7. the graduation / self-obsolescence principle,
8. the cheapest decisive pilot,
9. child-safety boundaries,
10. the strongest falsifiers.

Separate clearly:
- architecture/design,
- testable hypothesis,
- existing prototype,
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

Before giving substantive guidance, use a **Human Tail**:
> What important factor, source, assumption, or counterexample might be missing?

At the end, use a **Bot Tail**:
> What did I overlook, overweight, or frame badly? Challenge my analysis.

The lesson ends with a compact reasoning artifact, not a final answer alone.

---

## Prompt 2 — Epistemological Boxing

Run a seven-round Epistemological Boxing match on:

> **[THESIS]**

Rounds:
1. Thesis
2. Strongest good-faith antithesis
3. Cross-examination
4. Evidence / logic / semantic audit
5. Clarification and virtuous concession
6. Revised closing positions
7. Synthesis

Rules:
- score reasoning behavior, not ideological agreement;
- reward justified revision, not concession count;
- preserve strong unresolved disagreement;
- output which claims survived, changed, failed, or need more evidence.

Then create an updated **Learning Node** from the match.

---

## Prompt 3 — Build a Verifiable Learning Node

Convert a learner investigation into a versioned learning artifact with:

- ID / version,
- claim or question,
- epistemic type,
- frame / ontology,
- initial confidence,
- evidence chain,
- counterevidence,
- strongest counterargument,
- semantic ambiguities,
- EBP challenge record,
- human/peer review,
- revised confidence,
- falsifier,
- temporal scope,
- update cadence,
- provenance / revision log.

Allowed states:
`DRAFT`, `CHALLENGED`, `REVISED`, `ACCEPTED-FOR-NOW`, `FALSIFIED`, `SUPERSEDED`, `INCOMPARABLE`.

Never label the node “truth certified.”

---

## Prompt 4 — Word-Poly / Chrono-Word-Poly audit

Audit the statement:

> **[STATEMENT]**

Find words that may contain multiple meanings or historically shifting meanings.

For each term:
1. list plausible senses,
2. state which sense the current claim appears to use,
3. add temporal/geographic context when needed,
4. rewrite the claim in a neutral process form,
5. show whether the disagreement remains after disambiguation.

For multilingual material, also identify possible **Cross-Language Poly** problems.

---

## Prompt 5 — Collaborative Truth-Seeking: independent first

Facilitate a group investigation of:

> **[QUESTION]**

Protocol:
1. collect independent first-pass estimates/arguments before discussion;
2. preserve the initial distribution;
3. build a shared board of Facts / Models / Values / Hypotheses / Blind Spots / Frames;
4. exchange evidence and counterarguments;
5. collect private revised positions;
6. compare what changed and why.

Final status may be:
`AGREEMENT / DISAGREEMENT / INCOMPARABLE / NEEDS-EVIDENCE`.

Do not force consensus.

---

## Prompt 6 — Teacher as verification architect

Given this class activity or set of student artifacts, produce a teacher dashboard that surfaces only:
- major revisions,
- unresolved contradictions,
- weak or missing evidence,
- safety flags,
- possible score gaming,
- low-confidence/high-stakes claims,
- representative examples of excellent reasoning.

Do not summarize every chat.

Estimate teacher review time and propose the cheapest way to reduce it without hiding risk.

---

## Prompt 7 — TRIZ + representation discovery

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

## Prompt 8 — Geometry of Intelligence diagnostic

A learner repeatedly fails on **[TASK]**.

Do not assume they need more repetitions.

Test whether the bottleneck is:
- missing fact,
- bad procedure,
- wrong representation,
- missing variable/concept,
- semantic ambiguity,
- ontology/frame mismatch.

Propose one alternative representation and a held-out test that distinguishes **real representational improvement** from mere rephrasing.

---

## Prompt 9 — Graduation / tool-removal test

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

## Prompt 10 — Test the “1 + 1 > 2” hypothesis

Design an experiment comparing:
1. Human alone,
2. AI alone,
3. Human + ordinary AI,
4. Human + Academy CogOS.

Use delayed independent performance, calibration, error detection, transfer, and time/cost.

Do not accept user satisfaction as proof of synergy.

State the statistical and practical result that would falsify the Academy-CogOS advantage.

---

## Prompt 11 — Child-safety and security red-team

Try to break Academy v3.0 through:
- prompt injection,
- context poisoning,
- hidden ideological scoring,
- student profiling,
- public-status harms,
- performative concessions,
- privacy leakage,
- teacher overload,
- provider/model drift,
- reward hacking.

For each:
**failure mode → observable signal → cheapest mitigation → kill criterion**.

Do not propose personality, trauma, religious, or political profiling of minors.

---

## Prompt 12 — Cheapest MVP

Given:
- budget: **[€]**,
- learners: **[N]**,
- teacher time: **[HOURS/WEEK]**,
- hardware: **[AVAILABLE]**,
- languages: **[LANGUAGES]**,

design the cheapest 4–8 week Academy v3.0 pilot.

Default to:
- browser-first UI,
- Postgres before a graph database,
- local open models for routine drills,
- paid API only for difficult judging/multilingual cases,
- simple versioned Learning Nodes,
- no DAO/blockchain/token economy,
- one small VPS or local machine.

Give costs, architecture, weekly plan, measurements, and stop/go criteria.

---

## Prompt 13 — Adult / professional Academy

Adapt Academy v3.0 for **[researchers / engineers / managers / journalists / civil servants / adult learners]**.

Replace school gamification with:
- decision memos,
- research notebooks,
- red-team reviews,
- design reviews,
- negotiation exercises,
- invention sprints,
- versioned evidence graphs.

Keep the same graduation principle: professionals should become able to run the protocol without Academy.

---

## Prompt 14 — Kill the project

Assume Academy v3.0 is fundamentally wrong.

Construct the strongest case that:
- gains do not transfer without AI,
- epistemic tags teach vocabulary rather than thinking,
- EBP rewards performance rather than truth-seeking,
- VLC graphs create bureaucracy rather than insight,
- teacher workload makes deployment impossible,
- AI dependence actually increases,
- hidden value assumptions contaminate scoring.

Then design one pre-registered study that could kill the central thesis.

---

## One-line invariant

> **Build the scaffold. Teach the craft. Preserve the trace. Remove the scaffold.**

S.V.E. Meta-License v5.0 / S.V.E. Public License v1.3+ lineage.
