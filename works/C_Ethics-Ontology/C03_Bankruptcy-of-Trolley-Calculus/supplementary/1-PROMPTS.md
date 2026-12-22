# PROMPTS.md
### Companion prompt set for *The Bankruptcy of Trolley Calculus*
Paper 2 of the SVE series · Dr. Artiom Kovnatsky · preprint v0.1

**How to use.** Attach `bankruptcy_of_trolley_calculus.pdf` to a chat with any capable LLM, then
paste the prompts below in order. Prompts are written to be copy-pasted verbatim. If your model
cannot read attachments, paste the **Context capsule** first.

> **Two standing warnings.**
> **(1) Sycophancy.** LLMs reward-model toward praise; a glowing review of this paper is weak
> evidence about the paper and strong evidence about the model. Always run §4 before believing §1.
> **(2) Hallucination.** Models invent theorems and misattribute results. Run §3 before citing
> anything an LLM tells you about this text.

---

## 0. Context capsule (paste only if the model cannot open the PDF)

```
Paper: "The Bankruptcy of Trolley Calculus: Why the Utilitarian Arithmetic of Persons Is
Formally Incoherent" (Kovnatsky, 2026).
Target: "trolley calculus" = any procedure that (i) assigns each person a nonnegative real
number, (ii) ranks outcomes by the sum, (iii) mandates the arg max. Instances: Bentham,
Moral Machine, Value of a Statistical Life, QALY, scalar RLHF reward.
Claim: four presuppositions each fail formally -> five independent "collapses".
 I  Existence: Kant's price/dignity dichotomy taken literally yields a lexicographic order,
    which admits no real-valued representation (Debreu-type theorem); framing cycles make
    marginal moral value a non-exact 1-form, so no scalar potential exists.
 II Closure: Arrow, Arrhenius, unbounded-utility paradoxes, transfinite absorption.
 III Stability: Goodhart -- any deployable proxy self-destructs under arg max.
 IV Foundation: Gödel II, Tarski, Moore's open question; Sidgwick's confessed dualism.
 V  Object: Fungibility Lemma -- additive calculi price persons by construction.
Constructive residue: maximality over partial orders, a "do not do wrong" floor, external
anchoring in an invariant kernel Phi (developed in the companion TIK paper).
```

---

## 1. Orientation (5 minutes)

1. "Summarise this paper in 200 words for someone who has never read moral philosophy. Do not
   use the words *utilitarian* or *deontological*."
2. "Reproduce the paper's argument as a numbered chain: which four presuppositions does it
   attribute to trolley calculus, and which formal result is aimed at each? Mark any link where
   the paper's own text is doing the work versus where a cited theorem is."
3. "Explain Figure 1 (the collapse map) in prose. Which collapses attack stages of the pipeline
   and which attack the frame the pipeline sits in?"
4. "Read Table 1 only. Now state the paper's whole thesis from the table alone, without reading
   the sections."

## 2. Comprehension, section by section

5. "§2, Theorem 1: explain the lexicographic non-representability result to a numerate reader
   who has never met Debreu. Why does the proof use disjoint intervals and rationals? What
   exactly must be true of Kant's price/dignity distinction for the theorem to bite?"
6. "§2.4, Proposition 2: the paper models framing effects and preference reversals as a
   non-exact 1-form with nonzero holonomy. Restate this without the geometry. Is the empirical
   evidence cited (Tversky 1969; Lichtenstein–Slovic 1971; Tversky–Kahneman 1981) adequate to
   the formal claim?"
7. "§2.5: reconstruct the Value of a Statistical Life argument. In the paper's terms, what is the
   category error, and what exactly survives it?"
8. "§3: the paper grants Harsanyi's aggregation theorem as a steelman and then says it
   presupposes what §2 destroyed. Restate that move and check whether it is fair to Harsanyi."
9. "§5: which incompleteness claim is literal here and which is analogy? Quote the paper's own
   scope remark and judge whether it is honoured."
10. "§6: state the Fungibility Lemma and its proof in your own words. Is δ(D)=1 a definition
    disguised as a result, or a real consequence of additivity?"
11. "§6.3: explain the transfinite worth argument (the κ_i integral, the 1904 and 1889
    vignettes, ℵ-absorption, Cohen independence). What is the closing paradox?"
12. "§7: list precisely what the paper says survives the bankruptcy. Does the constructive
    residue actually let a hospital run a triage protocol tomorrow morning?"

## 3. Verification and anti-hallucination

13. "For every named theorem in this paper — Debreu representability, Arrow, Arrhenius,
    Goodhart, Gödel II, Tarski, Moore's open question — state the standard formulation from
    your own knowledge, then say whether the paper states it correctly. Flag anything you cannot
    verify rather than guessing."
14. "List every place where the paper moves from an established theorem to a claim about ethics.
    For each, name the bridge premise, and say whether the paper declares it as an axiom or
    slides across silently."
15. "Find any citation in the bibliography that looks wrong: wrong year, wrong journal, wrong
    author, or a work that may not exist. Be specific."
16. "Is the paper's use of Kant's 4:434 price/dignity passage textually accurate, or is the
    lexicographic reading stronger than Kant's own?"

## 4. Adversarial mode (run this before you trust anything above)

17. "You are a hostile referee for a top philosophy journal who thinks this paper is
    sophisticated crankery. Write the rejection report. Be specific and technical. No hedging,
    no compliments."
18. "Give me the three strongest objections you can construct that the paper does NOT already
    answer in O1–O4. Then say honestly whether each is fatal, serious, or cosmetic."
19. "Steelman the utilitarian reply: assume bounded utilities, approximate scalars, and a
    two-level Hare-style theory. Write the best possible defence of trolley calculus against
    this paper, then evaluate whether the paper's answers survive it."
20. "Calibration check: you may have been agreeable in earlier answers. Re-answer prompt 1
    assuming the paper is wrong, and tell me which of your two answers you actually believe."
21. "Where does the paper argue by rhetoric rather than by proof? Quote the sentences."

## 5. Application

22. "I build reward models. Translate this paper into three concrete design constraints for an
    RLHF or constitutional-AI pipeline, and one experiment that would falsify each."
23. "I am a lawyer arguing against damages calculations that price a life. Extract the two
    arguments from this paper that would actually work in a courtroom, and the one that would
    backfire."
24. "Design a replacement for a Moral Machine-style benchmark in which correct behaviour is
    refusal plus a stated reason. What would the scoring look like?"
25. "Write a 900-word blog post for a general audience based on this paper. Keep one metaphor
    from the original (compiler type error, butcher's scale, or Laputa's ruler) and drop the
    formalism."

## 6. By role

- **Mathematician:** "Ignore the ethics. Audit only the formal statements: Theorem 1,
  Proposition 2, and the Fungibility Lemma. Are they correct as stated? Are the hypotheses used?"
- **Philosopher:** "Locate this paper in the literature on incommensurability (Raz, Chang) and
  the separateness of persons (Rawls, Taurek, Williams). What is genuinely new, and what is a
  restatement in new notation?"
- **AI safety researcher:** "Read §4 and §5 as claims about deployed evaluators, not about human
  morality. What follows for benchmark design and for scalar reward?"
- **Economist:** "The paper attacks VSL and QALY. What would a health economist say back, and
  what part of practice would actually have to change?"
- **Theologian:** "The Dostoevsky epigraph and the closing 'returns the ticket' do real work.
  Is the paper's use of the Karamazov argument faithful to Dostoevsky's own?"

## 7. Russian / по-русски

- «Объясни статью на русском за 300 слов, без терминов *утилитаризм* и *деонтология*.»
- «Разбери Теорему 1: почему лексикографический порядок не вкладывается в ℝ, и что именно должно
  быть верно в кантовском различении цены и достоинства, чтобы теорема сработала.»
- «Где статья переходит от доказанной теоремы к этическому утверждению? Перечисли все такие
  мосты и назови посылку каждого.»
- «Ты враждебный рецензент. Напиши отказ. Технично, без комплиментов.»
- «Назови три возражения, на которые статья не отвечает в O1–O4.»

## 8. Cross-paper

26. "This is paper 2 of a four-paper series (Watchmen → Bankruptcy → Good Bye Lenin v3.0 →
    Hello, World v1.0, plus a Red Team audit). Read this one alone: what obligation does it
    leave unpaid, and which later paper claims to pay it?"
27. "Compare the Fungibility Lemma here with the Misanthropy Lemma in *Good Bye, Lenin v3.0*.
    The series claims they are the same theorem over different primitives. Is that claim
    justified?"

## 9. Cite

```bibtex
@misc{kovnatsky2026bankruptcy,
  author = {Kovnatsky, Artiom},
  title  = {The Bankruptcy of Trolley Calculus: Why the Utilitarian Arithmetic
            of Persons Is Formally Incoherent},
  year   = {2026},
  note   = {Zenodo preprint, v0.1},
  doi    = {10.5281/zenodo.XXXXXXX}
}
```

*Licensed under SVE Licence v1.3+ (share-alike). Criticism of the numbered axioms is the only
certification this work seeks.*
