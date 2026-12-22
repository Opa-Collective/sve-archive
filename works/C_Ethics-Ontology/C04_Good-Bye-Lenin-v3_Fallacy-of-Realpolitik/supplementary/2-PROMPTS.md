# PROMPTS.md
### Companion prompt set for *Good Bye, Lenin v3.0*
Paper 3 of the SVE series · Dr. Artiom Kovnatsky · preprint v0.1

**How to use.** Attach `good_bye_lenin_v3.pdf` to a chat with any capable LLM and paste the
prompts below in order. If your model cannot read attachments, paste the **Context capsule** first.

> **Two standing warnings.**
> **(1) Sycophancy.** A glowing LLM review is evidence about the model, not the paper. Run §4
> before believing §1.
> **(2) Political priors.** This paper touches live geopolitics. Ask any model to state which
> way it is leaning before you weigh its verdict — and run the same prompts on two different
> models.

---

## 0. Context capsule (paste only if the model cannot open the PDF)

```
Paper: "Good Bye, Lenin v3.0: The Thermodynamic and Geometrical Fallacy of Realpolitik"
(Kovnatsky, 2026).
Target: balance-of-power realism (Morgenthau, Kissinger, Brzezinski, Waltz) and its
re-implementation as algorithmic statecraft. "Lenin" labels an ontology, not a biography:
v1.0 dialectical materialism, v2.0 20th-century realism, v3.0 optimisation of "national
interest" over a fixed board.
Five axioms attacked:
 R1 Closure  -- no politically relevant boundary flux
 R2 Conservation -- power is a fixed stock (zero-sum)
 R3 Additivity -- coalition capability = sum of members
 R4 Objecthood -- agents have fixed, exogenous response functions
 R5 State primacy -- persons enter only as coefficients
Key results: open-system thermodynamics vs R1; the Great Enrichment (~30x per capita) and the
share-normalised CINC index as a measurement artifact vs R2; strictly competitive games are a
Lebesgue-null subset of game space, plus the natal counterexample (1+1>2) vs R3; the Lucas
critique, reflexivity and constructed anarchy vs R4, with the security dilemma modelled as
Jacobi divergence under negative curvature (so long-horizon foresight is unavailable -- the
Grand Chessboard is a reductio of itself); a Misanthropy Lemma vs R5.
Conditional theological section under premises T1-T2 (kernel Phi, Girard, grace as a
non-conservative operation). Constructive residue: Niebuhrian sin-realism minus closure,
Versailles vs the Marshall Plan, and 1989.
```

---

## 1. Orientation (5 minutes)

1. "Summarise this paper in 200 words for a reader who follows the news but has never read
   international-relations theory."
2. "List axioms R1–R5 and, for each, the single result the paper uses to break it. Which of the
   five would you attack first if you had to defend realism?"
3. "Explain Figure 1 (the sealed-room map) in prose: which collapses hit the pipeline stages and
   which hit the frame?"
4. "Explain why the film *Good Bye, Lenin!* is used as a thermodynamic diagram rather than as a
   decoration. Is the analogy load-bearing or ornamental?"

## 2. Comprehension, section by section

5. "§2: restate the isolated/closed/open taxonomy and Prigogine's dissipative structures, then
   say precisely which of realism's claims requires the isolated-system regime."
6. "§2.2, Proposition 1: the paper argues that conservation of power is empirically dead by a
   factor of ~100. Reconstruct the argument. What must a realist deny to survive it?"
7. "§2.2, Remark on CINC: explain the share-normalisation point. Is it true that the standard
   capability index sums to 1 by construction, and if so, what follows for 'zero-sum' evidence?"
8. "§3, Proposition 2: give the dimension count showing strictly competitive games are
   measure-zero in bimatrix game space. Is the proof correct? Is 'measure-zero therefore
   non-generic' a fair inference for social reality?"
9. "§3: explain the natal counterexample — why does the paper say every human birth refutes
   conservation of subjects? Distinguish conservation of *power* from conservation of *subjects*."
10. "§4.1: explain the Lucas critique and Wendt's 'anarchy is what states make of it' as attacks
    on the same axiom. Why does the paper say billiard balls do not read each other's fear?"
11. "§4.2, Corollary 1: reconstruct the reductio. If interaction geometry has negative curvature,
    why is long-horizon foresight unavailable — and does that really convict *The Grand
    Chessboard* of self-refutation?"
12. "§4.3: state the Misanthropy Lemma and its proof. Is misanthropy-by-construction a
    substantive result or a consequence of how the paper defined its terms?"
13. "§5: this section is conditional on premises T1–T2. Restate the four theological arguments
    (content, mechanism, bookkeeping, fruits). Then delete the section and tell me what survives."

## 3. Verification and anti-hallucination

14. "Check every empirical claim: the Great Enrichment figures (Maddison, McCloskey), the growth
    in sovereign-state count, and the CINC construction. Which are accurate, which are
    approximations, and which cannot you verify?"
15. "List every step where the paper moves from mathematics or physics to a claim about states.
    Name the bridge premise for each and say whether the paper declares it."
16. "Verify the Brzezinski 1998 *Nouvel Observateur* interview and the Shawcross Cambodia
    material as the paper uses them. Note any contested provenance."
17. "Is the Jacobi/Anosov material stated correctly as mathematics, independent of its
    application?"

## 4. Adversarial mode (run before trusting anything above)

18. "You are a hostile referee at a leading IR journal who considers this paper a category
    error. Write the rejection report. Technical, specific, no compliments."
19. "Defend realism at full strength: relative gains, anarchy, the security dilemma as a
    structural fact, and the empirical record of balancing behaviour. Then judge whether this
    paper's collapses survive your defence."
20. "The paper contrasts Versailles with the Marshall Plan. Attack that comparison as
    cherry-picked: confounders, selection, the role of nuclear weapons and hegemony. How much of
    the paper's thesis depends on it?"
21. "Give me three objections not answered in O1–O4, and rank them: fatal, serious, cosmetic."
22. "Calibration check: re-answer prompt 1 on the assumption the paper is wrong, then tell me
    which of your two answers you actually believe and why."

## 5. Application

23. "I advise a foreign ministry. Convert this paper into four practical tests I can apply to a
    policy memo to detect closed-system reasoning."
24. "What would an 'open-system' metric of national success look like, given the paper's attack
    on share-based indices? Sketch two candidates and their failure modes."
25. "I work on multi-agent AI. Restate R1–R5 as assumptions frequently baked into multi-agent
    RL environments, and say what changes if each is dropped."
26. "Write a 1000-word essay for a general audience using the sealed-room image, no equations."

## 6. By role

- **Political scientist:** "Which parts of this are standard constructivist and liberal-IR
  critique in new clothing, and which are actually new?"
- **Economist:** "Assess the use of Ricardo, Axelrod, superadditive cooperative games, and the
  Maddison series. Any misuse?"
- **Mathematician:** "Audit Proposition 2 and the Jacobi equation material only. Correct as
  stated? Hypotheses used?"
- **Historian:** "Evaluate the 1914, Cambodia, Afghanistan, Versailles and Marshall material.
  Where is the paper on solid ground and where is it compressing?"
- **Theologian:** "Assess §5: is Girard's mimetic theory used correctly, and is the claim about
  grace as a non-conservative operation defensible?"

## 7. Russian / по-русски

- «Объясни статью на русском за 300 слов человеку, который читает новости, но не знает теорий МО.»
- «Перечисли аксиомы R1–R5 и результат, которым статья ломает каждую. Какую бы ты защищал первой?»
- «Объясни артефакт нормировки CINC: правда ли, что индекс силы суммируется в единицу по
  построению, и что из этого следует?»
- «Ты враждебный рецензент журнала по международным отношениям. Напиши отказ, технично.»
- «Атакуй сравнение Версаля и Плана Маршалла как подобранное под вывод. Сколько тезиса от него
  зависит?»

## 8. Cross-paper

27. "This is paper 3 of a series. Compare the Misanthropy Lemma here with the Fungibility Lemma
    in *The Bankruptcy of Trolley Calculus*: the series claims they are one theorem over
    different primitives. Test that claim."
28. "The next paper (*Hello, World v1.0*) claims to build the open alternative. From this paper
    alone, list what that construction must deliver to count as honest."

## 9. Cite

```bibtex
@misc{kovnatsky2026lenin,
  author = {Kovnatsky, Artiom},
  title  = {Good Bye, Lenin v3.0: The Thermodynamic and Geometrical Fallacy of Realpolitik},
  year   = {2026},
  note   = {Zenodo preprint, v0.1},
  doi    = {10.5281/zenodo.XXXXXXX}
}
```

*Licensed under SVE Licence v1.3+ (share-alike). The target of critique is a published doctrine
through its canonical texts, not the persons of its authors.*
