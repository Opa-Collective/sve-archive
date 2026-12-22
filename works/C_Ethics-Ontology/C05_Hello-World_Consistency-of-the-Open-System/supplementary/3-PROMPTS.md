# PROMPTS.md
### Companion prompt set for *Hello, World v1.0*
Paper 4 of the SVE series (the constructive one) · Dr. Artiom Kovnatsky · preprint v0.1

**How to use.** Attach `hello_world_v1.pdf` to a chat with any capable LLM and paste the prompts
below in order. If your model cannot read attachments, paste the **Context capsule** first.

> **Standing warning.** This is the paper most likely to be over-praised by an LLM, because it
> is constructive, theological, and full of named theorems — a flattery magnet. Run §4 first if
> you only have time for one section.

---

## 0. Context capsule (paste only if the model cannot open the PDF)

```
Paper: "Hello, World v1.0: The Consistency of the Open System -- A Positive Axiomatics for the
Person, Synergy, and Grace" (Kovnatsky, 2026).
Position: two prior papers proved impossibility results (the utilitarian arithmetic of persons
and the balance-of-power arithmetic of states each have no coherent model). An impossibility
claim owes a possibility proof; this paper pays it.
Five dual axioms of an open ethical architecture O = (P, X, >=, F, J, Phi):
 A1 Subject   -- persons are primitives, never coefficients; no scalar map X -> R required
 A2 Openness  -- a flux operator J enlarges the domain (birth, truth, grace)
 A3 Synergy   -- value is superadditive under genuine union (1+1>2)
 A4 Negative floor -- choice is maximality over an admissible set, never arg max over all X
 A5 External anchor -- Phi is not derivable inside O; no self-certification
Main results:
 Thm 1 (Maximality, after Sen): finite X, acyclic strict part, non-empty floor => non-empty
   maximal set. Choice without any scalar; incomparability is not paralysis.
 Thm 2 (Bonnet-Myers): positive Ricci curvature => compactness and bounded diameter. Read in
   the model's dictionary: estrangement has bounded diameter, conjugate points give reunion
   (the geometry of the Prodigal Son) -- the healed dual of the Anosov divergence of paper 3.
 Thm 3 (Consistency): an explicit finite model satisfies A1-A5 simultaneously; by Gödel's
   completeness theorem, model existence = consistency.
 Lemma (Totalization): any architecture that scalarizes, optimizes and self-certifies erases
   the subject -- so trolley calculus and Realpolitik are one object in two categories.
Theology is conditional on premises T1-T2: ordo amoris generates the partial order, Buber's
I-Thou is A1, Levinas's critique of totality is the Totalization Lemma, and the Great
Commandment is a two-generator presentation of Phi. The series then halts under its own
termination protocol.
```

---

## 1. Orientation (5 minutes)

1. "Summarise this paper in 200 words. What debt does it say it owes, and how does it claim to
   pay it?"
2. "State axioms A1–A5 and pair each with the closed axiom it is the dual of (from the two
   preceding papers). Which pairing is the weakest?"
3. "Explain Figure 1: what enters the architecture from outside the boundary, and why does the
   paper draw the kernel above the frame rather than inside it?"
4. "Read Table 1 alone and reconstruct the whole trilogy from it."

## 2. Comprehension, section by section

5. "§2, Theorem 1: give the proof in your own words. Explain the difference between
   *maximisation* and *maximality*, and why completeness of the preference relation is not
   needed. Does this really retire the paralysis objection?"
6. "§2: the paper says common law already runs this architecture — partial orders of precedent,
   decision by maximality. Is that an accurate description of adjudication or a flattering
   analogy?"
7. "§3.1: assess the empirical support for A2–A3 — Ostrom's commons, Bacharach's team reasoning,
   the natal argument. Which is strongest, which is weakest?"
8. "§3.2: state Bonnet–Myers precisely, including its hypotheses. Then state exactly what the
   paper claims when it reads the theorem as 'estrangement has bounded diameter'. Where is the
   mathematics and where is the interpretation?"
9. "§4.1: explain 'Tarski read positively' — the claim that transcendence is theorem-shaped. Is
   that a legitimate reading of the undefinability theorem, or an equivocation?"
10. "§4.2, Theorem 3: walk through the finite model. Does it really satisfy all five axioms?
    Attack the model: is A2 (the flux) doing genuine work, or is it decorative?"
11. "§4.3: state the Totalization Lemma and check its proof. Is the unification of the
    Fungibility and Misanthropy Lemmas earned, or asserted?"
12. "§5: identify every claim that depends on premises T1–T2. Delete them all and report what
    remains standing."
13. "§6: the paper applies its own termination protocol and halts. Is that intellectually
    serious or a rhetorical gesture?"

## 3. Verification and anti-hallucination

14. "For Gödel's completeness theorem, Bonnet–Myers, Sen's maximality, and Tarski's
    undefinability: state the standard formulation and check the paper's usage. Flag anything
    you cannot verify instead of guessing."
15. "Consistency proved by exhibiting a model shows only that the axioms can be satisfied
    somewhere. Say clearly what Theorem 3 does NOT show, and check whether the paper overclaims."
16. "Audit the use of Augustine's *ordo amoris*, Scheler, Buber and Levinas: accurate, or
    convenient?"

## 4. Adversarial mode (start here if short on time)

17. "You are a hostile referee who thinks this paper mistakes a toy model for a political
    philosophy. Write the rejection report. Specific, technical, no compliments."
18. "The strongest attack: 'a four-option finite model tells us nothing about governing millions
    of agents; there is no algorithm, no complexity bound, no numbers'. Press it as hard as you
    can, then assess the paper's reply that CMDPs supply the floor and Pareto fronts supply
    maximality."
19. "Attack A5: 'the external kernel just relocates dogma — who watches Phi?' Push until the
    paper's answer either holds or breaks."
20. "Superadditivity cuts both ways: mobs, cartels and conspiracies are superadditive too. Does
    A3 accidentally bless collective evil? Is the floor's lexical priority enough?"
21. "Calibration check: re-answer prompt 1 assuming this paper is intellectually hollow. Then
    tell me which answer you believe."

## 5. Application

22. "I design AI agents. Convert A1–A5 into an architecture spec: what replaces the scalar
    reward, how a hard constraint layer is sourced, and what the agent does when the admissible
    set is empty."
23. "Write the pseudocode for a decision procedure implementing floor-filter plus maximality
    over a partial order, and name the failure modes."
24. "How would an institution — a hospital ethics board, a regulator, a city council — adopt
    this? Give a one-page protocol and the first three places it would break."
25. "Write a 1000-word popular essay on 'choice without a number', using the Prodigal Son
    geometry, no equations."

## 6. By role

- **Mathematician:** "Audit Theorems 1 and 3 and the Totalization Lemma only. Correct as stated?
  Are all hypotheses used? Is anything trivial dressed as substantive?"
- **AI safety researcher:** "Read this as an alternative to scalar reward maximisation. What is
  implementable today, what is research, and what is not even well-posed yet?"
- **Philosopher:** "Is 'positive axiomatics of grace' a category error? Compare with Levinas's
  own resistance to systematisation."
- **Theologian:** "Assess the two-generator presentation of Phi via the Great Commandment, and
  the reading of Luke 15 through conjugate points. Devotionally moving but doctrinally sloppy?"
- **Engineer:** "Ignore the theology. Is there enough here to build something? What is missing?"

## 7. Russian / по-русски

- «Объясни статью на русском за 300 слов: какой долг она признаёт и чем его платит.»
- «Теорема 1: в чём разница между максимизацией и максимальностью и почему полнота отношения
  предпочтения не нужна? Снимает ли это возражение о параличе?»
- «Теорема Бонне–Майерса: сформулируй точно, с гипотезами. Где здесь математика, а где
  интерпретация про «ограниченный диаметр отчуждения»?»
- «Ты враждебный рецензент: статья принимает игрушечную модель за политическую философию.
  Напиши отказ.»
- «Удали посылки T1–T2 и скажи, что остаётся стоять.»

## 8. Cross-paper

26. "Take all four papers. Is the series actually one argument, or three demolitions plus an
    unrelated construction? Defend your answer from the texts."
27. "The audit paper (*Red Team v1.0*) grades sixteen attacks on this architecture. Before
    reading it, write your own list of the ten strongest attacks, then compare."

## 9. Cite

```bibtex
@misc{kovnatsky2026hello,
  author = {Kovnatsky, Artiom},
  title  = {Hello, World v1.0: The Consistency of the Open System},
  year   = {2026},
  note   = {Zenodo preprint, v0.1},
  doi    = {10.5281/zenodo.XXXXXXX}
}
```

*Licensed under SVE Licence v1.3+ (share-alike). Criticism of axioms A1–A5 and premises T1–T2 is
the only certification this work seeks.*
