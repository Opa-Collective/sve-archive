# PROMPTS.md

## How to use this file

Attach the three PDFs from the S.V.E. **SKIG / Skin in the Game** project to an LLM, then paste one prompt below.

The prompts are arranged in **four groups of three**, with increasing depth:

1. **Orientation & Understanding**
2. **Critical Analysis & Verification**
3. **Application & Experimental Design**
4. **Research Frontier**

A separate **Prompt 0** lets the reader tell the LLM what they personally care about before choosing a path.

### Common instruction for all prompts

Treat the three attached PDFs as the **primary source corpus**. Distinguish clearly between:

- what the documents explicitly claim,
- what is heuristic / exploratory,
- what is externally verified in the documents,
- what is your own inference or proposed extension.

Do **not** treat multi-AI agreement as ground truth. Preserve the methodological distinction emphasized in the research note: AI models may generate hypotheses and expose disagreement, but verification requires independent evidence. Do not infer motives or character of named living persons beyond what the documents themselves establish.

---

# Prompt 0 — Personal Research Navigator

I am reading three connected S.V.E. documents on **Skin in the Game, consequence asymmetry, multi-AI analysis, and institutional verification**.

My background / interests:
**[WRITE HERE]**

What I want from these documents:
**[WRITE HERE]**

My preferred depth:
**[quick overview / technical / mathematical / methodological / applied / research-level]**

Please act as a research navigator.

1. Explain which parts of the three documents are most relevant to my interests and why.
2. Give me a compact map of the main ideas I need first.
3. Separate:
   - legacy SKIG heuristic results,
   - later methodological corrections,
   - concepts that appear genuinely reusable across domains.
4. Recommend an efficient reading order.
5. Suggest the **three most useful questions I should ask next**.
6. If my interests suggest a possible research project, formulate one concrete research direction and explain what evidence would be needed to make it falsifiable.

Do not merely summarize the PDFs. Tailor the answer to my stated interests.

---

# Group I — Orientation & Understanding

## Prompt 1 — What is the project actually saying?

Read all three PDFs and explain the project to an intelligent reader who has not seen it before.

Focus on the evolution from:

**Skin in the Game → Risk–Ethics Asymmetry → Consequence Gap → verifiable system-design primitive.**

Explain:

- the original motivation,
- what the multi-AI experiment attempted,
- what was later recognized as heuristic or fragile,
- what the final methodological note keeps,
- what it deliberately rejects,
- and why this evolution makes the project scientifically stronger.

End with a **one-paragraph statement of the strongest surviving claim** and a **one-paragraph statement of what the documents do NOT establish**.

---

## Prompt 2 — Build the conceptual map

Construct a rigorous conceptual map of the framework using the three PDFs.

At minimum, explain and relate:

- responsibility radius \(R\),
- personal exposure \(E\),
- Consequence Gap \(G = R - E\),
- normalized asymmetry \(A\),
- feedback latency \(\tau\),
- irreversibility \(I\),
- payoff curvature \(\kappa\),
- downside floors,
- the audit vector \(H = (A,\tau,I,\kappa)\),
- principal–agent / moral-hazard structure,
- AI disagreement as an uncertainty signal.

For every concept, provide:

1. a plain-language definition,
2. its mathematical or operational meaning,
3. what kind of evidence would be required to measure it,
4. one likely failure mode or ambiguity.

Then show the whole framework as a compact text diagram or dependency graph.

---

## Prompt 3 — Three documents, three epistemic levels

Compare the three PDFs as three different epistemic layers of one research programme.

For each document, identify:

- its main purpose,
- its strongest contribution,
- its weakest or most fragile claims,
- what type of evidence it uses,
- what later document corrects or reframes from the earlier one.

Then produce a table with columns:

**Claim / Source document / Evidence type / Confidence / Still retained? / What would falsify it?**

Pay particular attention to the distinction between:

- heuristic scoring,
- statistical structure generated from heuristic scores,
- externally checkable public facts,
- formal mathematical arguments,
- research proposals.

Do not average these evidence levels together.

---

# Group II — Critical Analysis & Verification

## Prompt 4 — Reconstruct and audit the legacy SKIG analysis

Reconstruct the original SKIG analytical pipeline from the source PDFs as faithfully as possible.

Identify:

- the variables that were scored,
- how the Risk–Ethics Asymmetry Index was constructed,
- the role of the multi-AI panel,
- the reported clustering / ANOVA / Cohen's \(d\) / correlation results,
- the defense-profit convexity claim,
- the downside-protection claim,
- the main cross-model disagreements.

Then audit the pipeline.

For every step, ask:

- Is this a measurement, a heuristic, a model output, or an interpretation?
- What assumptions are hidden?
- Could actor selection, prompt wording, correlated training data, or arbitrary weights generate the result?
- Which conclusions survive even if the numerical scores are discarded?

Finish with a **minimal defensible version** of the original SKIG result.

---

## Prompt 5 — Treat disagreement as data

The documents argue that disagreement among LLMs can be useful, but the final note warns that disagreement is not automatically evidence about the world.

Analyze this tension deeply.

Using the three PDFs:

1. catalogue the main cross-model disagreements,
2. classify each disagreement as potentially caused by:
   - factual error,
   - rubric ambiguity,
   - temporal ambiguity,
   - hidden weighting,
   - model calibration,
   - training-data correlation,
   - policy/safety behavior,
   - genuine ambiguity in the underlying phenomenon,
3. explain what external test could distinguish these explanations.

Then design a better multi-LLM protocol using:

- blinded model identity,
- prompt perturbations,
- model/version logging,
- source-level fact verification,
- Krippendorff's \(\alpha\) or another defensible reliability statistic,
- uncertainty intervals,
- leave-one-model-out analysis.

The goal is to turn **AI disagreement into a measurable research object** rather than a rhetorical observation.

---

## Prompt 6 — Adversarially falsify the strongest claims

Act as a skeptical reviewer whose job is to make this project fail if it can.

Attack the following claims one by one:

- there is a "categorical cliff" rather than a smooth gradient,
- institutional insulation is structurally important,
- convex private upside can bias risk-taking,
- downside floors matter,
- physical proximity is informative,
- high consequence asymmetry is dangerous,
- the framework generalizes beyond geopolitics.

For each claim:

1. state the strongest version found in the PDFs,
2. identify the weakest assumption,
3. give the best counterexample or alternative explanation,
4. define a decisive falsification test,
5. say what weaker claim would survive if the strong one fails.

Use the project’s own corrections — including heterogeneous defense-sector behavior, the revised "zero downside" claim, and the Papperger counterexample — as examples of productive falsification.

End with a ranked list of the **three claims most worth trying to falsify first**.

---

# Group III — Application & Experimental Design

## Prompt 7 — Apply the framework to a new domain

Apply the S.V.E. consequence-asymmetry framework to this domain:

**[INSERT DOMAIN: AI governance / medicine / finance / climate policy / cybersecurity / infrastructure / corporate governance / other]**

Do not copy the geopolitical scoring system mechanically.

Instead:

1. define domain-specific versions of \(R\) and \(E\),
2. decide whether scalar \(G\) is meaningful or a vector representation is necessary,
3. define \(A,\tau,I,\kappa\),
4. identify downside floors and convex private upside if they exist,
5. map the decision network and consequence network,
6. identify what can be measured directly and what remains latent,
7. propose at least two counterexamples that could break the framework.

Produce a compact **audit template** that could actually be used on real cases in this domain.

---

## Prompt 8 — Design a serious measurement system

Design a measurement theory for the Consequence Gap and the audit vector \(H=(A,\tau,I,\kappa)\).

Your design must avoid the main weakness of the original RAI score: hidden or arbitrary scalar weighting.

Include:

- observable units for responsibility and exposure,
- vector-valued \(R\) and \(E\),
- normalization rules,
- treatment of unknown values,
- time dependence \(H(t)\),
- confidence intervals / uncertainty propagation,
- ordinal vs. cardinal variables,
- handling of family, legal, financial, physical, reputational, and institutional exposure,
- inter-rater reliability where human or AI coding is unavoidable,
- sensitivity analysis for all weighting choices.

Then answer:

**Under what conditions is a single scalar index scientifically defensible, and when should the framework refuse to collapse the vector into one number?**

Provide equations where useful.

---

## Prompt 9 — Design a causal study, not a retrospective score

Turn the framework into a causal research programme.

Choose one concrete setting and formulate a study that tests whether changing consequence exposure or incentive curvature changes behavior.

Possible natural experiments include:

- executive-compensation redesign,
- liability reform,
- election / office transition,
- insurance changes,
- clawback activation,
- security shocks,
- mandatory audit regimes,
- delegated AI deployment,
- policy sunset clauses.

Specify:

- treatment,
- control,
- outcome variables,
- causal graph / DAG,
- confounders,
- identification strategy,
- temporal window,
- robustness checks,
- negative controls,
- pre-registration criteria,
- what result would falsify the theory.

The final output should look like the methods section of a publishable empirical paper.

---

# Group IV — Research Frontier

## Prompt 10 — From one decision-maker to a responsibility graph

The original framing begins with a decision-maker \(i\), but real institutions distribute authority across networks.

Generalize the framework from one actor to a **decision graph**.

Develop a model containing:

- nodes for decision-makers, institutions, contractors, regulators, and affected populations,
- weighted authority edges,
- causal-contribution edges,
- consequence-exposure edges,
- time delays,
- reversibility,
- private payoff curvature.

Explore whether responsibility can be allocated using:

- Shapley values,
- causal contribution,
- counterfactual intervention,
- flow / centrality measures,
- or another principled decomposition.

Define what a **network-level Consequence Gap** might mean.

Then identify at least three non-obvious phenomena that become visible only in the graph formulation — for example responsibility diffusion, bottleneck actors, sacrificial nodes, or concentrated upside with distributed downside.

---

## Prompt 11 — AI governance as the hardest test case

Use the three PDFs to develop a rigorous extension of the framework for advanced AI systems.

Start from the observation that an AI system may have a very large consequence radius while having no intrinsic capacity to suffer loss.

Therefore, exposure must be traced to human and legal principals.

Develop an AI-governance version of the framework that includes:

- model developer,
- deployer,
- user,
- executive leadership,
- insurer,
- regulator,
- affected third parties,
- autonomous or semi-autonomous agents.

Define measurable analogues of:

- \(R\),
- \(E\),
- \(A\),
- \(\tau\),
- \(I\),
- \(\kappa\),
- downside floors,
- revocable authority,
- incident feedback.

Then ask:

1. When does delegation to AI increase the Consequence Gap?
2. Can liability, capital-at-risk, insurance, audit duties, or deployment revocation restore alignment?
3. Could an AI system itself ever meaningfully have "skin in the game," or is that category mistake unavoidable?

End with a proposed **AI Consequence Integrity Audit**.

---

## Prompt 12 — Create the next research paper

Using all three PDFs as the source corpus, propose the strongest possible follow-up research paper.

Do not merely extend the existing text. Find the deepest unresolved question.

Your proposal must contain:

- a precise research question,
- the novel contribution,
- formal definitions,
- at least one theorem / proposition / falsifiable conjecture,
- a causal or empirical identification strategy,
- a dataset design,
- adversarial validation,
- counterexamples,
- negative results that would still be scientifically valuable,
- expected figures / diagrams,
- a minimal reproducibility package,
- and a publication-ready title + abstract.

Prefer ideas that make the framework **more general, more falsifiable, and less dependent on subjective scoring**.

Also identify one direction that sounds impressive but should **not** be pursued yet because the current evidence does not support it.

Finally, give a staged roadmap:

**Phase 1: smallest decisive experiment → Phase 2: replication → Phase 3: general theory.**
