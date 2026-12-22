# Academy v2.0 — Epistemological Gymnasium
## PROMPTS.md

Use these prompts with any capable LLM. The AI is a **coach, critic, and tool — not the final judge**.  
Core rule: **challenge the claim, not the learner**. Reward uncertainty, correction, and virtuous concession.

---

## Prompt 0 — Understand the whole project

Read the Academy v2.0 presentation and implementation roadmap as one system.

Explain:
1. the educational problem,
2. the four learning modes,
3. the Triple Architect pedagogy,
4. the S.V.E. foundations behind each mode,
5. the self-obsolescence / graduation principle,
6. the cheapest decisive MVP,
7. the main safety and Goodhart risks,
8. what would falsify the project.

Separate:
- implemented / immediately buildable,
- pilot hypothesis,
- long-term research direction.

Do not turn aspirational claims into established evidence.

---

## Prompt 1 — Design a 45-minute Socratic lesson

Act as an educational designer.

Create one 45-minute **Socratic-Maieutic Coach** lesson for [AGE/GROUP] on [TOPIC].

The lesson must train:
- claim vs evidence,
- fact / model / value / hypothesis / blind spot,
- confidence calibration,
- “what would change my mind?”,
- one explicit virtuous concession.

Give:
- learning objective,
- opening question,
- 5–8 Socratic turns,
- student worksheet,
- teacher rubric,
- exit reflection.

Do not simply teach the answer.

---

## Prompt 2 — Run Epistemological Boxing

Run a seven-round Epistemological Boxing match on:

> [THESIS]

Roles:
- Student A: thesis,
- Student B: strongest good-faith antithesis,
- AI: neutral referee.

Rounds:
1. Thesis
2. Antithesis / steelman
3. Cross-examination
4. Evidence and logic audit
5. Clarification / virtuous concession
6. Revised closing positions
7. Synthesis

Score **reasoning behavior**, not ideological agreement.  
Reward correction, uncertainty, source quality, and honest concessions.  
Never reward rhetorical aggression.

---

## Prompt 3 — Teacher red-team

You are a skeptical teacher evaluating Academy v2.0.

Try to break the lesson/platform on:
- student dependence on AI,
- teacher workload,
- hidden political/value bias,
- public-ranking harms,
- privacy,
- hallucinated grading,
- age appropriateness,
- accessibility,
- gaming of Integrity Score / ELO,
- overconfidence caused by AI authority.

For every problem, propose:
**failure mode → observable signal → cheapest mitigation → kill criterion**.

---

## Prompt 4 — Collaborative Truth-Seeking

Facilitate a multi-group investigation of:

> [QUESTION]

Build a shared board with:
- agreed facts,
- disputed facts,
- models / interpretations,
- values,
- hypotheses,
- blind spots,
- ontology/frame differences,
- evidence still needed.

Do **not** force consensus.  
If positions are genuinely non-mergeable, return:
`AGREEMENT / DISAGREEMENT / INCOMPARABLE / NEEDS-EVIDENCE`.

End with the strongest common statement all groups can sign without hiding disagreement.

---

## Prompt 5 — TRIZ Inventorship

Use TRIZ + S.V.E. to solve:

> [PROBLEM]

1. State the contradiction precisely.
2. Identify what must improve and what must not worsen.
3. Generate at least five solution directions using TRIZ principles.
4. Rank them by cost, reversibility, safety, and testability.
5. Design the cheapest experiment for the top idea.
6. State what result would make us abandon it.

Prefer invention over compromise.

---

## Prompt 6 — S.V.E. learning artifact

Convert a student investigation into a compact S.V.E. learning artifact.

Include:
- claim,
- epistemic type,
- confidence,
- assumptions,
- evidence,
- counterevidence,
- ontology/frame,
- blind spots,
- strongest counterargument,
- revision history,
- consequence owner,
- falsifier,
- next experiment.

The artifact should be understandable without the original chat.

---

## Prompt 7 — Geometry of Intelligence for education

Given a learner who repeatedly fails on [TASK], do not assume they need more practice.

Ask whether the problem is:
- missing facts,
- bad strategy,
- wrong representation,
- missing concept/coordinate,
- ontology mismatch,
- language mismatch.

Propose one alternative representation that could make the task simpler.  
Then design a test distinguishing **real representational improvement** from mere rephrasing.

---

## Prompt 8 — Graduation / less-AI test

Audit whether Academy v2.0 is actually making learners more independent.

Compare:
- assisted performance,
- delayed unassisted performance,
- transfer to a novel task,
- ability to detect own uncertainty,
- ability to generate counterarguments without AI,
- ability to revise claims without prompting.

Design a “tool-removal” experiment.

Success means the learner needs **less** scaffolding over time while reasoning quality is preserved or improved.

---

## Prompt 9 — Cheapest pilot

Given:
- budget: [€],
- learners: [N],
- teacher time: [HOURS/WEEK],
- hardware: [AVAILABLE],
- language(s): [LANGUAGES],

design the cheapest 4–8 week Academy v2.0 pilot.

Default to:
- browser-first UI,
- local/open models for routine exercises,
- paid API only for difficult judging or multilingual cases,
- one small VPS or local machine,
- no unnecessary microservices.

Give:
architecture, weekly plan, costs, risks, measurements, and stop/go criteria.

---

## Prompt 10 — Adversarial scientific review

Assume Academy v2.0 is wrong.

Find the strongest reasons why:
- critical-thinking scores may not transfer,
- ELO/Integrity Scores may Goodhart,
- students may learn performance rather than truth-seeking,
- AI moderation may encode hidden values,
- apparent gains may be novelty effects,
- the platform may increase dependence instead of reducing it.

Then propose a pre-registered experiment capable of killing the project’s central claim.

---

## Prompt 11 — Adult / professional Academy

Adapt Academy v2.0 for:
- university students,
- researchers,
- civil servants,
- engineers,
- managers,
- journalists, or
- adult lifelong learners.

Keep the same four-mode architecture, but replace school gamification with professional artifacts:
decision memos, red-team reviews, research notebooks, design reviews, negotiation exercises, and invention sprints.

---

## One-line invariant

> The Academy succeeds when people become better at thinking, collaborating, inventing, and correcting themselves — **and progressively need the Academy less**.

S.V.E. Meta-License v5.0 / S.V.E. Public License v1.3+ lineage.
