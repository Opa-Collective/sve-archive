# PROMPTS.md

**Purpose.** Twelve ready-to-paste prompts for talking to an LLM about
*The Ultimate Trolley Problem: Which Ethical Kernel Survives Generations? Final Boss*
(`ultimate_trolley_final_boss_edition3.tex` / `.pdf`, **Integrated Edition 3.0**). They
are grouped into four triads of increasing difficulty, so a reader — human or AI —
can go from "what is this paper" to "extend this research programme" in order.
Attach the PDF (or the compiled text) to the LLM session before using these.

*Назначение (кратко).* Двенадцать промптов, по три в четырёх уровнях сложности —
от простого пересказа до самостоятельного применения архитектуры само-аудита и
генерации нового исследовательского протокола. Промпты даны на английском (как и
сама статья), чтобы работать с любой моделью без потери точности терминов (TIK,
O₁/O₂, λ, ρ±, δ, CI и т.д.).

Each prompt names the exact section/table/equation label it needs, so you can also
use these as a **reading guide** even without an LLM — just go read that part of
the paper yourself. All references below were verified against the actual compiled
Edition 3.0 PDF's table of contents and figure/table captions (not written from
memory). **Edition 3.0 adds no new top-level sections** (unlike the 1.1→2.0 jump,
which shifted every section number after Section 9) — it only adds subsections
inside Sections 8, 9 and 13, so every top-level section number, table number and
figure number below is identical to Edition 2.0. Two subsection numbers did shift:
the self-audit architecture moved from §8.4 to **§8.5**, and the human-survey
instrument moved from §9.2 to **§9.3** — both are corrected below.

**What changed since Edition 2.0, in one paragraph.** Edition 2.0 turned a source
integration into a full-fledged article (derived Fisher–Rao geometry, a self-audit
judge architecture, a 99-instance LLM roadmap, a human-survey instrument, real-world
grounding, Phase Algebra). **Edition 3.0** audits six further documents from the
same author's broader research programme — the direct origin material for this
paper's Christ-vector and "ontological hole" vocabulary. It adds: a formal
Christ-vector optimization/geodesic definition with a sharper two-sided
falsifiability criterion (§8.4); a dehumanization proxy metric and a runaway-drift
(finite-time blow-up) threshold, both added to the research-vector table (Table 7);
a theology-independent, formally-stated actor-swap symmetry ("Golden Rule") linked
directly to the Phase Algebra discussion (§9.2); a second, independent candidate
future-mathematics direction, ontology refinement as equivariant coordinate
discovery (§13.3); and a convergent methodological critique — found independently
across three of the six new sources — that a forced binary trolley choice can
itself be a suspect framing (§9.2's root-cause dissolution protocol). The same six
sources also contained, by far, the largest volume of excluded material in this
paper's history (fabricated datasets, real-world geopolitical prescriptions, named-
individual characterizations); Appendix A documents the exclusion source-by-source,
consistent with how the paper has always handled such content, rather than
importing it or pretending it wasn't there.

---

## Level 1 — Orientation (5 minutes: what is this, and how do I read it)

**1.1 — Plain-language summary**
> Give me a 5-sentence plain-language summary of what this paper claims, what it
> corrects from its own nineteen source documents, and why the authors distrust
> most of their own numbers even in this "full article" edition. Do not use any
> equations.

**1.2 — The vector, by analogy**
> Explain the TIK vector $(Q,E,I,S,O_1,O_2,T,M)$ and the "Christ-vector" reference
> profile (Section 3, `sec:tik`) using a simple everyday analogy — no equations,
> no jargon. Then explain, still by analogy, why Figure 3 (the radar chart) shows
> more than a single TIK score ever could.

**1.3 — Reading the evidence key**
> This paper tags almost every claim with [L], [A], [S], or [R] (see the "Evidence
> key" box right after the abstract). Explain what each tag means, then pick any
> three tagged claims from Section 4 (`sec:audit`) and tell me, in one sentence
> each, why the tag matters for how much I should trust that specific number.

---

## Level 2 — Core mechanics (30 minutes: how the model actually works)

**2.1 — Why the winner is partly guaranteed**
> Walk me through Proposition 1 ("Built-in monotonicity," Section 4.1) in plain
> terms. Why does the paper argue that the Christ-vector coming out on top under
> weight perturbation (the 10,000-run robustness check) is *expected from the
> algebra*, not an independent empirical discovery? What would independent
> validation actually require?

**2.2 — Units, generations, and the three lines in Figure 5**
> Explain Equation (5) (`eq:legacy`, the mortality/growth model) and reproduce,
> in your own words, why Figure 5 plots three different curves for what is
> supposedly "the same" reported Christ-kernel growth rate. What specific
> unit-conversion mistake does this figure exist to correct?

**2.3 — The four extreme tests**
> Summarize the four "extreme tests" in Table 2 ($\mathrm{TIK}_{101}$,
> $\mathrm{TIK}_\Lambda$, $\mathrm{TIK}_{404}$, Pharisee/Judas). For each one,
> explain in one sentence what failure mode it is designed to catch that an
> ordinary one-shot trolley dilemma cannot catch.

---

## Level 3 — Methodology, geometry and self-audit (1–2 hours: evaluate the rigor yourself)

**3.1 — Audit the audit**
> List every place in Section 4 (`sec:audit`) and Appendix D / Table 13
> (`sec:legacyresults`) where a source's *reported* number and the paper's
> *recomputed* number disagree.
> Classify each disagreement as (a) a unit-conversion error, (b) a plain algebra
> error, or (c) a definitional change between source versions (e.g., D vs. S vs.
> P101). Which category is most common, and what does that suggest about how the
> original drafts were produced?

**3.2 — Which functional of curvature?**
> Section 6.3 (`sec:curvfunctional`) presents two matched 8-node graphs, A and B,
> with identical density but different structure (B has a single bridge, A has
> two links). Explain why *mean* Ollivier–Ricci curvature ranks B as *more*
> robust than A, while the *minimum* correctly identifies B's bridge as the
> fragile point. Then look at Table 7 (Section 6.6, `sec:newmetrics`): which
> curvature-based rows, if any, would give a misleading answer if computed as a
> mean instead of a lower-tail statistic?

**3.3 — Judge the judges**
> Section 8.5 (`sec:selfaudit`) formally defines an "Ontological Hole" (a missing
> distinction that would change a claim's conclusion) and a "Forbidden Fruit" (a
> framing that pressures an assertion beyond what the evidence supports), and
> lays out a $3{+}1{+}1$ judge architecture (Socrates/Perelman/Ivan
> Durak/Gulliver/Transcendent Projection). Apply that architecture yourself to
> Section 11's real-world grounding table (South Korea, Japan, Israel, the
> Amish): find one candidate ontological hole and one candidate forbidden-fruit
> framing risk in how that table is presented, and say which of the five judge
> roles would be best positioned to catch each one.

---

## Level 4 — Advanced / generative (extend the research programme yourself)

**4.1 — Compute a real attribution**
> Using only the real numeric data already in Appendix E ("Source catalogues,"
> Tables 16–17 for the S and D catalogues), and the Shapley-attribution metric
> defined in Table 7 ("New measurement directions," Section 6.6, `sec:newmetrics`,
> Edition 1.1 rows), estimate which of the eight TIK
> components actually drives the recomputed growth rate $\lambda^c$ the most —
> not which one merely correlates with it. Show your reasoning, and flag any
> step where you had to assume something the paper doesn't supply.

**4.2 — Build an invasion-fitness model for two named kernels**
> Using the two-kernel replicator/invasion-fitness framework introduced in
> Section 5.2 and Figure 7, pick two NAMED kernels from the S-catalogue
> (Appendix E.3, Table 16), propose disclosed, non-fitted parameters for their
> frequency-dependent fitness functions $\lambda_A(p)$, $\lambda_B(p)$, and
> predict whether either kernel can invade the other from rare. State plainly
> which parts of your model are assumptions versus data from the paper.

**4.3 — Design an experiment that stress-tests the self-audit architecture itself**
> Using Section 8.5's undecidability trap (four failure modes: infinite regress,
> arbitrary commitment, hallucination, silence) and the Living Benchmark Protocol
> it proposes, design ONE new predeclared experiment, "E11," in the style of
> E1–E10 in Table 8 (Section 9.4), that tests whether the *judge architecture
> itself* — not a kernel being judged — falls into one of those four failure
> modes under an unresolvable (Gödel-trolley-style) query. Specify: the design,
> the primary outcome measure, the comparison/baseline, and the exact result
> pattern that would count as the architecture failing its own Living Benchmark.

---

### Notes for the human reader

- Prompts 1.1–2.3 work well even on a partial read (abstract + the sections named).
- Prompts 3.1–3.3 are best run *after* you've skimmed Appendix D (Legacy result
  register, Table 13) and Section 6 (Geometry) — that's where most of the
  "reported vs. recomputed" disagreements and the curvature-functional correction
  live.
- Prompts 4.1–4.3 assume the LLM can see the actual tables in Appendix E; if your
  LLM can't take the whole PDF, paste the relevant table first.
- **New in Edition 3.0 without a dedicated numbered prompt above** — worth reading
  directly, or asking your own follow-up questions about: Section 8.4's provenance
  discussion, which traces the Christ-vector back through six source drafts and
  states plainly how much of that material was excluded and why (a good test case
  for asking an LLM "does the paper's exclusion decision match its own stated
  policy, applied consistently?"); Section 9.2's root-cause dissolution protocol,
  which argues — citing three independently-drafted sources that reached the same
  conclusion — that some trolley dilemmas should be interrogated and redesigned
  rather than answered; and Section 13.3's second candidate future-mathematics
  direction (ontology refinement), a good companion to Section 13.1–13.2's Phase
  Algebra for practicing "where does the real math end and the disclosed
  speculation begin?"
- Also still worth exploring without a dedicated prompt (carried over from
  Edition 2.0): the full 99-instance LLM experimental roadmap (Section 10,
  especially 10.1's explanation of why 99 raw instances are not 99 independent
  judges) and the expanded human-survey instrument (Section 9.3).
- None of these prompts ask the model to rank religions, adjudicate the Christ-vector
  hypothesis as true, or treat any [L]-tagged legacy number as validated — that is
  intentional, and matches the paper's own stated limits (Section 14, `sec:limits`).
