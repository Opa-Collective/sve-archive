# PROMPTS.md

Twelve questions for reading, testing and attacking the Phase Algebra series
(Parts I–IV and the companion note). They escalate: 1–3 orient, 4–6 go
technical, 7–9 turn adversarial, 10–12 are open research.

Each prompt states what a good answer must contain, because a question without
an acceptance criterion invites an essay instead of an answer.

---

## 1–3 · Orientation

**1. What is the one identity this whole series rests on, and why is it an
identity rather than an analogy?**

> A good answer names Mat₂(ℝ) ≅ Cl(2,0) explicitly, gives the four coordinates
> (E, F, G, H), and states what makes it checkable: the even and odd parts form
> two phasors whose moduli are invariant under two-sided rotation, so
> σ = ρ₊ ± ρ₋. Answers that stop at "matrices are multivectors" have not
> answered.

**2. Where is the boundary between what is measured, what is designed, and what
is speculative — and where does each part of the series sit?**

> Parts I–III report measurements including failures; Part IV is a design note
> with two verified identities and no implementation; the companion sorts
> everything onto one map. A good answer can place at least three specific
> claims on the correct side of each line.

**3. Why does this work report orthogonality and the spectral tail separately
from reconstruction error?**

> Because a small ‖A − UΣVᵀ‖ can coexist with a broken singular-vector basis.
> A good answer explains why that combination is possible and names a case
> where it happens.

---

## 4–6 · Technical

**4. Why can two independently computed rotor angles contradict each other, and
what exactly does that imply about closed-form solvability?**

> Pairs (i,j) and (i,k) share axis i. Counting: n(n−1) angles against n(n−1)
> parameters in (U,V) means independently computed angles are overdetermined.
> A good answer connects this to the n ≤ 4 boundary and to why iteration is
> structural rather than an implementation choice.

**5. The total bivector energy of a table has a closed form. Derive it, and say
what it costs the original claim.**

> E∧ = ½[(tr G)² − ‖G‖²_F] = e₂(λ), computable in O(nd²) instead of O(n²d²),
> zero exactly at rank one, and normalized it equals 1 − 1/PR. What it costs:
> the energy is a function of the Gram matrix, so as a scalar diagnostic it
> carries nothing new — only the orientation does.

**6. Why is the second Absolute's rotor hyperbolic, and what does that buy?**

> Signature (1,1) generates boosts, which scale rather than turn; det is
> preserved instead of the norm. It buys a single rotor stream of two kinds,
> covering Σ as well as U and V — and it costs the Frobenius invariant, so the
> boost must come last.

---

## 7–9 · Adversarial

**7. Pick the three weakest claims in the series and say precisely what would
falsify each.**

> A strong answer will not choose the ones already labelled speculative — those
> are easy. It will find claims presented as settled whose evidence is thinner
> than the presentation.

**8. The golden layer produced eleven orders of magnitude on clustered spectra
and nothing on the Jordan profile. Propose the experiment that distinguishes
"resonance was broken" from "we got lucky on one family".**

> A good answer proposes sweeping the rotation number through rational and
> irrational values and predicts what each hypothesis implies about the shape
> of the resulting curve.

**9. Argue the strongest case that this entire programme is a reformulation
with no operational advantage — then say what evidence would defeat your own
argument.**

> The case is available: most components are classical, the pipeline is
> unimplemented, and the measured comparison is 10–40× slower. The second half
> is the harder half: name the measurement that would change your mind, and be
> specific about the matrix class.

---

## 10–12 · Open research

**10. Design the structure detector. Which four O(n²) tests, what does each
change asymptotically, and what is the false-positive cost?**

> Circulant, Kronecker, low effective rank, hierarchical. A good answer gives
> the test, the resulting complexity, and — the part usually skipped — what
> happens when the detector fires on a matrix that is only approximately
> structured.

**11. Find one task where the signed Plücker coordinates beat their norms.**

> Every diagnostic in the series except temporal circulation is a wedge *norm*,
> hence a function of the Gram matrix. Either exhibit a task where orientation
> is decisive, or argue that the bivector's contribution is permanently a
> reparametrization rather than information.

**12. Under what device model does the monotone acceptance law survive phase-
setting noise and finite extinction ratio?**

> The rollback rotor is itself imprecise on hardware. A good answer writes the
> noise model first, re-derives the guard under it, and states the threshold
> beyond which the guarantee fails — which is the precondition for any photonic
> claim in this series being more than an aspiration.

---

## How to use these

For a reader: 1–3 in order, then jump to 9. If the answer to 9 is convincing in
both directions, the rest will make sense.

For a reviewer: 7 and 9 first. They are the ones the author most wants
answered by someone else.

For an implementer: 4, 6, 10 — then the shift experiment from the companion
note, which is a few lines and targets the one profile where the method fails
outright.
