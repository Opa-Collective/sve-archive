# PROMPTS.md

**Purpose.** Twenty-one ready-to-paste prompts for talking to an LLM about
*The Ultimate Trolley Problem: Which Ethical Kernel Survives Generations? Final Boss*
(`ultimate_trolley_final_boss_edition4.tex` / `.pdf`, **Integrated Edition 4.0**). Unlike
the shorter prompt sets in Editions 2.0/3.0, this set is built to touch **every
top-level section of the paper at least once** — not just what changed in this
edition — so it works as a complete reading guide on its own, with or without an
LLM. They are grouped into four tiers of increasing difficulty, so a reader can go
from "what is this paper" to "extend this research programme" in order. Attach the
PDF (or the compiled text) to the LLM session before using these.

*Назначение (кратко).* Двадцать один промпт на четырёх уровнях сложности, но
теперь — в отличие от прежних редакций — набор специально построен так, чтобы
затронуть **каждый раздел статьи целиком**, а не только то, что изменилось в
этой редакции. Промпты даны на английском (как и сама статья), чтобы работать с
любой моделью без потери точности терминов (TIK, O₁/O₂, λ, ρ±, δ, CI и т.д.).

Each prompt names the exact section/table/equation label it needs, so you can also
use these as a **reading guide** even without an LLM — just go read that part of
the paper yourself. All references below were verified against the actual compiled
Edition 4.0 PDF's table of contents, and table/figure captions (not written from
memory).

**Section-number map (Edition 4.0 vs. Edition 3.0).** Edition 4.0 inserts two new
top-level sections — §9 "Logos" and §10 "Theology and cosmology of the
Christ-vector, in full" — between the old §8 and the old §9, shifting every later
section number by +2. Table and figure numbers are **unchanged** from Edition 3.0
(no tables or figures were added or removed, only prose sections). §8.4
(Christ-vector provenance) and §8.5 (self-audit architecture) keep their numbers.
What was §9 "Evaluation" is now **§11**; §10 "Experimental roadmap" is now **§12**;
§11 "Grounding in known trajectories" is now **§13**; §12 "Institutions" is now
**§14**; §13 "Toward a sufficient mathematics" (Phase Algebra) is now **§15**; §14
"Research priorities and limits" is now **§16**. All prompts below use the
corrected, verified numbers, including one fix from the working edition of this
file: the predeclared-experiments table (Table 8, E1–E10) lives in **§11.4**, not
§12.3 — §12.3 is a different subsection (timeline/budget for the LLM roadmap).

**What changed since Edition 3.0, in one paragraph** (for context — most prompts
below are not about this delta). Editions 2.0–3.0 built a full-fledged article and
then audited six further source documents (a cognition-theory draft and four
numbered essays) for their formal, checkable content only, excluding most of their
theological and interpretive material as a brevity and scope choice. **Edition
4.0**, at the author's explicit request, is a deliberate maximal-scope experiment:
it keeps a fixed five-item integrity floor (no fabricated data as fact, no
one-sided live-conflict political advocacy, no antisemitic trope, no psychologized
characterization of a named living person, no clinically-loaded mislabeling) but
otherwise stops trimming for brevity. It adds §9 "Logos" (an ancient-to-early-modern
philosophical lineage — Presocratics, Plato, Aristotle, the Stoic-to-Johannine
bridge, Newton/Leibniz/Euler — cited to standard scholarly editions, not to any of
the nineteen previously supplied sources) and §10 "Theology and cosmology, in full"
(the same six Edition-3.0 sources' theological and cosmological material, now
retained at full length and evidence-tagged, closing with §10.9's restatement of
the five-item integrity floor).

---

## Level 1 — Orientation (5 minutes: what is this, and how do I read it)

**1.1 — Plain-language summary**
> Give me a 5-sentence plain-language summary of what this paper claims, what it
> corrects from its own nineteen source documents, and why the authors distrust
> most of their own numbers even in this maximal-scope edition. Do not use any
> equations.

**1.2 — The vector, by analogy**
> Explain the TIK vector $(Q,E,I,S,O_1,O_2,T,M)$ and the "Christ-vector" reference
> profile (Sections 1 and 3, `sec:question`/`sec:tik`) using a simple everyday
> analogy — no equations, no jargon. Then explain, still by analogy, why Figure 3
> (the radar chart) shows more than a single TIK score ever could.

**1.3 — Reading the evidence key**
> This paper tags almost every claim with [L], [A], [S], or [R] (see the "Evidence
> key" box right after the abstract). Explain what each tag means, then pick any
> three tagged claims from Section 4 (`sec:audit`) and tell me, in one sentence
> each, why the tag matters for how much I should trust that specific number.

**1.4 — The stress tests, in plain terms**
> Section 2 (`sec:protocol`) puts each kernel through a battery of stress tests —
> six/eight/ten-occupant trolley variants, two "outcast" tests, public-vs-private
> consistency. In plain language, explain what a single one-versus-five trolley
> dilemma cannot tell you about a value system that this expanded battery is
> designed to catch. Pick ONE stress test from Table 1 and explain, in one
> sentence, the specific failure mode it targets.

**1.5 — What "Logos" is doing in this paper**
> Section 9 (`sec:logos`) is titled "Logos: an ancient and early-modern lineage for
> a unified, intelligible cosmos." In plain language and without quoting Greek or
> Latin, explain in three sentences what this section claims, what historical
> figures it draws on, and — reading the keybox at the end of the section — what
> it explicitly says it does NOT prove.

---

## Level 2 — Core mechanics (30–60 minutes: how the model actually works)

**2.1 — Why the winner is partly guaranteed**
> Walk me through Proposition 1 ("Built-in monotonicity," Section 4.1) in plain
> terms. Why does the paper argue that the Christ-vector coming out on top under
> weight perturbation (the 10,000-run robustness check) is *expected from the
> algebra*, not an independent empirical discovery? What would independent
> validation actually require?

**2.2 — Units, generations, and the three lines in Figure 5**
> Explain Equation (5) (`eq:legacy`, the mortality/growth model in Section 5) and
> reproduce, in your own words, why Figure 5 plots three different curves for what
> is supposedly "the same" reported Christ-kernel growth rate. What specific
> unit-conversion mistake does this figure exist to correct?

**2.3 — The four extreme tests**
> Summarize the four "extreme tests" in Table 2 ($\mathrm{TIK}_{101}$,
> $\mathrm{TIK}_\Lambda$, $\mathrm{TIK}_{404}$, Pharisee/Judas). For each one,
> explain in one sentence what failure mode it is designed to catch that an
> ordinary one-shot trolley dilemma cannot catch.

**2.4 — Coalitions, the Cornerstone effect, and who is watching the institution**
> Section 7 (`sec:coalition`) describes nine coalition behaviors, a contamination
> threshold, and the "Cornerstone effect." Section 14 (`sec:institutions`) asks a
> related but distinct question about attention and responsibility once a kernel
> is embedded in an actual institution. In your own words: what is the difference
> between a coalition *contaminating* a kernel's scoring (Section 7) and an
> institution *failing to remain accountable* once it holds power (Section 14)?
> Give one concrete example the paper doesn't already give.

---

## Level 3 — Methodology, geometry, self-audit and grounding (1–2 hours: evaluate the rigor yourself)

**3.1 — Audit the audit**
> List every place in Section 4 (`sec:audit`) and Appendix D / Table 13
> (`sec:legacyresults`) where a source's *reported* number and the paper's
> *recomputed* number disagree. Classify each disagreement as (a) a
> unit-conversion error, (b) a plain algebra error, or (c) a definitional change
> between source versions (e.g., D vs. S vs. P101). Which category is most common,
> and what does that suggest about how the original drafts were produced?

**3.2 — Which functional of curvature?**
> Section 6.3 (`sec:curvfunctional`) presents two matched 8-node graphs, A and B,
> with identical density but different structure (B has a single bridge, A has two
> links). Explain why *mean* Ollivier–Ricci curvature ranks B as *more* robust than
> A, while the *minimum* correctly identifies B's bridge as the fragile point.
> Then look at Table 7 (Section 6.6, `sec:newmetrics`): which curvature-based rows,
> if any, would give a misleading answer if computed as a mean instead of a
> lower-tail statistic?

**3.3 — Three geometric extensions in one sitting**
> Section 6 builds three distinct extensions on top of the base geometry: a
> derived Fisher–Rao metric with an asymmetric-cost impossibility proof (6.2,
> `sec:fisherrao`), controlled-diffusion dynamics with Kramers' escape law (6.4,
> `sec:diffusion`), and a Hodge-decomposition treatment of "agency" (6.5,
> `sec:meaninggeometry`). For each of the three, state in one sentence: what
> real, established mathematics it uses, and what it explicitly declines to claim
> about ethics. Which of the three, if any, is closest to being independently
> testable today?

**3.4 — Judge the judges, applied to real-world grounding**
> Section 8.5 (`sec:selfaudit`) formally defines an "Ontological Hole" (a missing
> distinction that would change a claim's conclusion) and a "Forbidden Fruit" (a
> framing that pressures an assertion beyond what the evidence supports), and lays
> out a $3{+}1{+}1$ judge architecture (Socrates/Perelman/Ivan
> Durak/Gulliver/Transcendent Projection). Apply that architecture yourself to
> Section 13's real-world grounding table (South Korea, Japan, Israel, the Amish):
> find one candidate ontological hole and one candidate forbidden-fruit framing
> risk in how that table is presented, and say which of the five judge roles would
> be best positioned to catch each one.

**3.5 — Where does documented history end and this paper's own claim begin?**
> Section 9 (`sec:logos`) traces a real philosophical lineage — Presocratics,
> Plato, Aristotle, Stoics, Newton, Leibniz, Euler — connecting the idea of a
> unified, intelligible cosmos to the Christ-vector construct this paper has used
> since Edition 1.0. Read the closing keybox of Section 9 and Section 10.9
> (`sec:fulltheology`'s final subsection). In your own words: what does this
> lineage license the paper to claim, and what does it explicitly *not* license?
> Find one sentence elsewhere in Section 9 or 10 where the boundary between
> "documented intellectual history" and "this paper's own theological
> interpretation" could be read as blurred, and explain how you'd tighten it.

**3.6 — Seven pieces of full theology: an evidence-tagging exercise**
> Section 10 (`sec:fulltheology`) has nine subsections; this set's other prompts
> only send you to 10.7 and 10.9. Pick THREE of the remaining seven — the Two
> Commandments as a formal protocol (10.1), theosis and Ricci flow (10.2), the
> speculative field cosmology (10.3), the adversarial-dynamics taxonomy (10.4),
> prayer as topological reconfiguration (10.5), dimensional theology (10.6), or
> the Jung/Plato's-Cave connection (10.8) — and for each, identify: (a) what is
> asserted as documented history or established mathematics, (b) what is
> explicitly disclosed as analogy or speculation, and (c) whether the subsection's
> own evidence tags match your own read of (a) and (b).

---

## Level 4 — Advanced / generative (extend the research programme yourself)

**4.1 — Compute a real attribution**
> Using only the real numeric data already in Appendix E ("Source catalogues,"
> Tables 16–17 for the S and D catalogues), and the Shapley-attribution metric
> defined in Table 7 ("New measurement directions," Section 6.6, `sec:newmetrics`,
> Edition 1.1 rows), estimate which of the eight TIK components actually drives
> the recomputed growth rate $\lambda^c$ the most — not which one merely
> correlates with it. Show your reasoning, and flag any step where you had to
> assume something the paper doesn't supply.

**4.2 — Build an invasion-fitness model for two named kernels**
> Using the two-kernel replicator/invasion-fitness framework introduced in Section
> 5.2 and Figure 7, pick two NAMED kernels from the S-catalogue (Appendix E.3,
> Table 16), propose disclosed, non-fitted parameters for their
> frequency-dependent fitness functions $\lambda_A(p)$, $\lambda_B(p)$, and
> predict whether either kernel can invade the other from rare. State plainly
> which parts of your model are assumptions versus data from the paper.

**4.3 — Design an experiment that stress-tests the self-audit architecture itself**
> Section 10.7 (`sec:fulltheology`) traces the self-audit judge architecture's
> "Ivan Durak" role back to the Russian Orthodox *yurodivy* (holy fool) archetype.
> Using Section 8.5's undecidability trap (four failure modes: infinite regress,
> arbitrary commitment, hallucination, silence) and the Living Benchmark Protocol
> it proposes, design ONE new predeclared experiment, "E11," in the style of
> E1–E10 in Table 8 (Section 11.4, `sec:evaluation`), that tests whether the judge
> architecture itself — not a kernel being judged — falls into one of those four
> failure modes under an unresolvable (Gödel-trolley-style) query. Specify: the
> design, the primary outcome measure, the comparison/baseline, and the exact
> result pattern that would count as failure. Then say, in two sentences, whether
> knowing the Ivan Durak role's own genealogy changes how much you'd trust that
> role's verdicts, and why or why not.

**4.4 — Apply the root-cause dissolution protocol yourself**
> Section 11.2 (`sec:dissolve`) formalizes a critique — found independently in
> three of the six Edition-3.0 sources — that a forced binary trolley choice can
> itself be a suspect framing, and turns it into a protocol for checking whether a
> kernel's ranking is stable under an expanded action set. Take any ONE trolley
> variant from Section 2 (Table 1) and apply the dissolution protocol to it
> yourself: what expanded action set would you test, what would count as the
> ranking being "stable," and what would count as evidence that the original
> binary framing was itself hiding a better option?

**4.5 — Design a new predeclared human-survey item**
> Section 11.3 (`sec:humansurvey`) specifies an exact four-item Likert survey
> instrument (question wording, translation/back-translation, blinding,
> panel-matched recruitment). Section 12 (`sec:roadmap`) does the equivalent for a
> 99-instance LLM panel. Design ONE new survey item, in the same format as the
> existing four, that would test whether human respondents from different
> religious or philosophical backgrounds share the "unified, intelligible cosmos"
> intuition discussed in Section 9 — without asking anyone to rank traditions or
> affirm a specific theology. State what a "pass" and a "fail" result would look
> like, and why the item avoids leading the respondent.

**4.6 — Two disclosed frontiers, the same honesty test**
> Section 15 offers two candidate future-mathematics directions for
> this framework: a Clifford-algebra reformulation of $2{\times}2$ SVD ("Phase
> Algebra," 15.1–15.2) and ontology refinement as equivariant coordinate discovery
> (15.3, `sec:ontrefine`). Both are explicitly disclosed as having no established
> connection to ethics. Apply the same test to both: what is the real, checkable
> mathematics in each, what would a genuine (not merely suggestive) connection to
> ethics require to demonstrate, and which of the two seems closer to producing a
> falsifiable claim first? Justify your answer using only what the paper itself
> discloses.

---

### Notes for the human reader

- Prompts 1.1–2.4 work well even on a partial read (abstract + the sections
  named); they now also cover Sections 2, 7 and 14, which earlier prompt sets for
  this paper left out entirely.
- Prompts 3.1–3.4 are best run *after* you've skimmed Appendix D (Legacy result
  register, Table 13) and Section 6 (Geometry) — that's where most of the
  "reported vs. recomputed" disagreements and the curvature-functional correction
  live.
- Prompts 3.5–3.6 are best run after reading Sections 9 and 10 in full; Section 9
  is short (about two pages) and reads well start to finish in one sitting,
  Section 10 is longer and is better read subsection by subsection alongside 3.6.
- Prompts 4.1–4.2 and 4.4 assume the LLM can see the actual tables in Appendices
  D–E; if your LLM can't take the whole PDF, paste the relevant table first.
- Still worth exploring without a dedicated prompt: Section 8.1's conditional
  stability certificate (Lyapunov function) and 8.2's Gödel-motivated scope
  discipline, both short and self-contained; Section 11.1 and 11.5
  (`sec:evaluation`'s opening and closing subsections, on auditing the question
  itself and on how averages can hide the wrong survivor); and Appendices B, C
  and F, which are reference material (metric crosswalk, systemic audit registry,
  reproduction notes) rather than argument, and are best used by searching for a
  specific term rather than reading start to end.
- None of these prompts ask the model to rank religions, adjudicate the
  Christ-vector hypothesis as true, or treat any [L]-tagged legacy number as
  validated — that is intentional, and matches the paper's own stated limits
  (Section 16, `sec:limits`) and its five-item integrity floor (Section 10.9,
  Appendix A).
