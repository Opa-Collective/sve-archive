# PROMPTS.md
### Companion prompt set for *Red Team v1.0*
Audit paper of the SVE series · Dr. Artiom Kovnatsky · preprint v0.1

**How to use.** Attach `red_team_v1.pdf` to a chat with any capable LLM and paste the prompts
below. This paper is itself an attack document, so the prompt set is inverted: the goal is not to
be convinced by the audit but to **beat it** — to find the attack the author missed and the
resolution that is really a dodge.

> **Standing warning.** An audit that an LLM calls thorough may simply be an audit that flatters
> the model's own priors. The single most valuable prompt in this file is §3.1: *find attack
> seventeen.*

---

## 0. Context capsule (paste only if the model cannot open the PDF)

```
Paper: "Red Team v1.0: An Adversarial Audit of the Open Architecture -- Sixteen Attacks, the
Extension Algorithm, and the Fiducial Axioms of Materialism" (Kovnatsky, 2026).
Position: the SVE series halted under its own termination protocol; this is the audit branch of
that protocol, adding no new normative axiom.
Asymmetry Lemma: by Gödel II a consistent system cannot certify its own consistency, but an
inconsistency would be witnessed by a finite, internally checkable derivation -- so self-
refutation is possible where self-certification is not. Adversarial self-audit is therefore the
unique logically legitimate form of self-examination.
Sixteen attacks A1-A16, each graded DEFLECTED / ABSORBED (by declared scope) / PROGRAMME
(conceded research) / WOUND (conceded, left open). The five discussed in prose: A2 the
engineering gap, A10 the kernel regress ("who watches Phi?"), A11 Gödel-abuse, A15 the
completeness hypothesis inside Bonnet-Myers, A9 publishing after the halt.
EXTEND algorithm: five gates (subject, floor, kernel [read-only], model [exhibit one], openness),
then provisional merge under a fruits audit; repentance is 'revert'. Monotone Safety
proposition: any finite chain of gated extensions preserves consistency and non-totalization.
Fiducial Symmetry proposition: by the Münchhausen trilemma every justificatory system terminates
in undemonstrated commitments; metaphysical materialism (distinguished from methodological
naturalism) is a faith in the structural sense, with credo M1-M8: causal closure, ontological
exhaustiveness, induction, intelligibility, cognitive reliability, emergence, value reduction,
progress soteriology.
Four open wounds: W1 the unbuilt engineering stack, W2 the terminal choice of anchor, W3 the
completeness of the moral manifold, W4 the three-tradition intersection behind Phi.
```

---

## 1. Orientation (5 minutes)

1. "Summarise this paper in 200 words. What is it for, and why does the author claim he is
   allowed to publish it after announcing the series had halted?"
2. "State the Asymmetry Lemma and its proof. Is the asymmetry between self-certification and
   self-refutation real, or a play on words?"
3. "Read Table 1 alone. Which verdicts look honest and which look like the author grading his own
   exam?"
4. "Explain Figure 1: the attack groups on the left, the EXTEND gate chain on the right."

## 2. Comprehension

5. "§2: take each of the five prose attacks (A2, A10, A11, A15, A9). For each, say whether the
   'strongest form' stated is genuinely the strongest form, or a softened version that is easier
   to answer."
6. "§3: explain the distinction between methodological naturalism and metaphysical materialism,
   and why the paper says it only attacks the second. Is the distinction maintained throughout?"
7. "§3, Fiducial Symmetry: state the Münchhausen trilemma and check the proposition's proof.
   Does the trilemma really apply symmetrically to materialism and theism?"
8. "§3, credo M1–M8: for each, say whether it is (a) genuinely unprovable from within science,
   (b) provable, or (c) not actually a commitment most materialists hold. Be specific and cite
   the best counter-argument for each."
9. "§4: walk through EXTEND gate by gate. Invent three candidate extensions — one that should
   pass, one that should fail at gate 1, one that should fail at gate 5 — and run them."
10. "§4, Monotone Safety: check the induction. Does 'blocked at every step' really imply 'absent
    from the union' for these properties?"
11. "§5: read the four wounds. Are they the real wounds, or comfortable ones chosen to look
    candid while the dangerous wound stays hidden?"

## 3. Beat the audit (the point of this file)

### 3.1 Find attack seventeen
12. "The paper lists sixteen attacks. Find attack seventeen: an objection to the SVE architecture
    that appears nowhere in Table 1, in the wounds, or in the prose sections. It must be
    non-trivial and not a rephrasing of an existing one. State it in its strongest form."
13. "Now find attacks eighteen and nineteen, from disciplines the series never engages —
    anthropology, law, cognitive science, complexity theory, or non-Western philosophy."

### 3.2 Audit the audit
14. "Which of the sixteen verdicts is most self-serving? Rewrite that grade as a hostile
    external referee would."
15. "The grades ABSORBED and PROGRAMME can function as sophisticated ways of saying 'you're
    right but I don't have to change anything.' Identify every place that happens."
16. "Attack A16 says the materialism section is a tu quoque, and the paper deflects. Adjudicate:
    is the deflection sound, or does the section still function rhetorically as 'you too'?"
17. "Is the Asymmetry Lemma being used to license something it does not license? Specifically:
    does 'self-refutation is possible' entail 'in-house red teaming is trustworthy'?"

### 3.3 Anti-sycophancy calibration
18. "Rate this paper 1–10 for intellectual honesty, then argue the opposite rating with equal
    force, then tell me which you actually believe and what evidence would move you."
19. "List the moves in this paper that are designed to make a reader feel the author is honest.
    Separate the ones that are honest from the ones that only perform honesty."

## 4. For the materialism section specifically

20. "You are a philosopher of science hostile to this section. Defend metaphysical naturalism:
    argue that M1–M8 are not faith commitments but the best inference from evidence, and that the
    'everyone has faith' move flattens an important distinction between provisional and dogmatic
    commitment."
21. "Is the Lewontin quotation used fairly in context? Check the original review and report."
22. "Which of M1–M8 would most working scientists actually deny holding, and does the paper's
    argument survive their denial?"
23. "Compare this section's argument to Plantinga, van Fraassen, Polanyi and Nagel as cited. Is
    the paper adding anything to them, or assembling them?"

## 5. Application

24. "I run an AI lab. Turn EXTEND into an internal governance procedure for adding capabilities
    or policies to a model spec. What audit artifacts would each gate produce?"
25. "Write a red-team checklist, derived from this paper, that any normative framework — secular
    or religious — should be able to pass. Ten items, no jargon."
26. "Design the experiment that would falsify Monotone Safety in practice."

## 6. By role

- **Logician:** "Audit only the Asymmetry Lemma and the Fiducial Symmetry proposition. Correct?
  Overstated?"
- **Philosopher of science:** "Assess §3 as a contribution to the naturalism debate. Novel or
  derivative?"
- **AI safety researcher:** "Is EXTEND implementable as a real policy-change process? What breaks
  at scale?"
- **Theologian:** "Assess wound W3: the paper says geometry locates but cannot settle perdition
  versus restoration. Is that the right theological reading of the completeness hypothesis?"
- **Sceptic:** "Assume the whole SVE series is an elaborate rationalisation of a prior faith
  commitment. What in these four papers is best explained by that hypothesis, and what resists it?"

## 7. Russian / по-русски

- «Объясни статью на русском за 300 слов: зачем она нужна и почему автор считает, что имеет право
  публиковать её после объявленной остановки серии.»
- «Найди атаку номер семнадцать: возражение против архитектуры SVE, которого нет ни в таблице, ни
  в разделе ран. Сформулируй в сильнейшей форме.»
- «Разбери кредо M1–M8: какие из них действительно недоказуемы изнутри науки, а какие
  большинство учёных вообще не разделяет?»
- «Какой из шестнадцати вердиктов наиболее удобен автору? Перепиши его как враждебный рецензент.»
- «Защити метафизический натурализм: докажи, что M1–M8 — это не вера, а наилучший вывод из
  данных.»

## 8. Cross-paper

27. "Read all four papers plus this audit. Does the audit actually attack the series' load-bearing
    claims, or only its periphery? Name the load-bearing claim you think is least defended."
28. "The series claims its only certification is external attack. Write the external attack
    document it deserves — three pages, hostile, technical."

## 9. Cite

```bibtex
@misc{kovnatsky2026redteam,
  author = {Kovnatsky, Artiom},
  title  = {Red Team v1.0: An Adversarial Audit of the Open Architecture},
  year   = {2026},
  note   = {Zenodo preprint, v0.1},
  doi    = {10.5281/zenodo.XXXXXXX}
}
```

*Licensed under SVE Licence v1.3+ (share-alike). External attacks on A1–A5, T1–T2 and M1–M8 are
invited: they are the only certification this series can receive.*
