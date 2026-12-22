# PROMPTS.md — Systemic Geometry Under Stress (v1.1)

Use these prompts with **Systemic Geometry Under Stress** and, when available, the source notes it integrates.

The 12 main prompts are arranged in four groups of three, with increasing depth. **Prompt 0** lets the reader tell the LLM what they personally care about.

## Common instruction for all prompts

Treat the supplied papers as the primary research corpus. Keep the following distinctions explicit:

- **[A]** analytic identity, theorem, or logically forced constraint under stated assumptions;
- **[M]** measured result from the supplied experiments;
- **[N]** negative result, correction, null result, or measured boundary;
- **[P]** synthesis proposal that still needs validation;
- **[X]** cross-domain or cross-programme transfer not yet established in that domain.

Never turn a heuristic screen into a certificate, a detector into a selector, a robustness result into antifragility, or an aggregate diagnostic into a person-level judgement. Treat the external AI review as proposal-generation/editorial input, not evidence. In particular, do not assume a fixed RAI/Consequence-Gap threshold, do not infer universal non-submodularity from Braess examples, and do not turn synthetic network results into direct regulatory prescriptions. If two source versions differ, prefer the later corrective result and explain the lineage.

---

# Prompt 0 — Personal Research Navigator

I am reading **Systemic Geometry Under Stress**, which integrates measurable social geometry, controlled diffusion, graph bottleneck detection, fortification, multilayer systems, antifragility, and consequence-aware governance.

My background / domain:
**[WRITE HERE]**

What I care about:
**[WRITE HERE]**

What I want to build, test, compare, or understand:
**[WRITE HERE]**

Preferred depth:
**[quick / mathematical / network-science / ML / control / governance / research-level]**

Please:

1. identify the parts of the synthesis most relevant to me;
2. explain the minimum conceptual vocabulary I need;
3. separate measured results from proposals and domain transfers;
4. identify the strongest negative result I should understand before adopting the framework;
5. recommend a reading order;
6. propose three follow-up questions tailored to my interests;
7. formulate one small falsifiable experiment in my domain, including the baseline and the result that would kill the idea;
8. tell me whether I should run a process-polarity test, placebo/no-action control, latent-layer null, or information-asymmetry test before trusting an intervention.

Do not merely summarize the paper. Build a research route for me.

---

# Group I — Orientation & Reconstruction

## Prompt 1 — Reconstruct the whole programme as one chain

Explain how the research evolves through the sequence:

**measurable state geometry → controlled dynamics → bottleneck detection → exact/heuristic cascade → failure hierarchy → intervention → signal-preserving constraints → adaptive repair → directed/multilayer stress → governance.**

For every transition state:

- what question forced the next paper;
- what mathematical object was added;
- what attractive earlier claim failed or had to be narrowed;
- what evidence changed the architecture.

End with a compact diagram and explain why the final object is a **verification-first intervention methodology**, not merely a graph-curvature method.

## Prompt 2 — Explain the load-bearing mathematics

Extract and explain the smallest set of mathematics needed to understand the programme.

At minimum cover:

- why a Riemannian distance cannot encode asymmetric transition cost;
- the role of `(M,g,b)`;
- Fisher–Rao geometry;
- the controlled Langevin diffusion and its generator;
- Kramers escape-time scaling;
- Ollivier–Ricci curvature;
- spectral gap / relaxation links;
- Laplacian edge updates `L -> L + δbb^T`;
- the exact Kantorovich lower/upper bracket;
- algebraic connectivity and the signal/Lyapunov quadratic forms;
- the Consequence Gap `G = R - E` and the vector governance view.

For each equation answer: **what does it establish, what does it not establish, and what measurement would make it useful?**

## Prompt 3 — Build the correction lineage

Create a chronological “idea → test → failure/correction → surviving rule” table.

Include, at minimum:

- asymmetric Riemannian metric → metric + drift;
- mean curvature → lower tail;
- curvature range `[-1,1]` → corrected range under the stated convention;
- plain Forman → rejected for bottleneck detection;
- augmented Forman → superseded by overlap at screening;
- hard common-neighbour rejection → falsified;
- primal LP early-stop → reversed into an exact two-sided bracket;
- CPU Sinkhorn speedup → not observed;
- threshold semantics on sparse graphs → ranking instead of level set;
- blind GNN rewiring → harm / do-no-harm correction;
- static “antifragility” → robustness only;
- closed repair loop → antifragility with placebo warning;
- cross-layer budget fungibility → mostly false;
- three independent control terms → repeated Laplacian forms.

Explain why preserving these failures is scientifically more important than presenting a smooth success narrative.

---

# Group II — Adversarial Audit

## Prompt 4 — Audit the bottleneck cascade stage by stage

Reconstruct the mature pipeline:

**optional Fiedler pre-screen → Tarjan promotion → overlap ranking → greedy-UB/Lipschitz-LB bracket → exact LP (or admissible rounded alternative).**

For each stage state:

- exact vs heuristic;
- computational purpose;
- where recall can be lost;
- what was measured;
- graph families where it helps;
- graph families where it fails or becomes pointless.

Then answer the hard question:

> When does the cascade remain meaningfully faster after an external recall audit, and when should one simply use Tarjan, betweenness, a cut method, or full Ollivier computation?

## Prompt 5 — Robustness, resilience, and antifragility are not synonyms

Reconstruct the source programme’s progression from static fortification to adaptive self-healing.

Distinguish precisely:

- survival;
- robustness;
- recovery;
- resilience;
- antifragility;
- continual repair that merely looks antifragile because a placebo also improves.

Use the static Taleb-test failure and the later closed-loop experiments as the central counterexample.

Design a stricter antifragility benchmark requiring:

- a shock distribution;
- no-repair baseline;
- placebo repair matched for intervention volume;
- adaptive policy;
- held-out shock families;
- cumulative side-effect accounting;
- a predeclared performance function.

Give a falsification criterion that would force the word “antifragile” to be withdrawn.

## Prompt 6 — Prove or break the process-relative bottleneck principle

The synthesis proposes that there is no universal “worst edge” independent of the process.

Test that claim using the source evidence on:

- curvature;
- `λ2`;
- directed curvature;
- signal damage;
- recovery;
- contagion;
- absorbing/default dynamics;
- multilayer transfer points;
- delay margin.

Construct at least three cases where the same intervention is:

1. beneficial under one declared process;
2. neutral under another;
3. harmful under a third.

Then formulate the minimum **Systemic Stress Contract** needed before an intervention ranking is scientifically meaningful.

---

# Group III — Application & Experimental Design

## Prompt 7 — Transfer the framework to a real domain

Apply the framework to:

**[INSERT DOMAIN: payments / banking / logistics / power+SCADA / telecom / cybersecurity / medicine / social systems / AI-agent networks / another domain]**

Do not copy the graph construction mechanically.

Define:

- nodes and edges;
- weights, direction, and time dependence;
- the process being protected;
- shock family;
- candidate bottleneck notions;
- exact simple baselines;
- validation outcome;
- intervention budget;
- Braess/side-effect scan;
- governance and consequence ownership.

State which parts are direct source transfer **[X]** and which are genuinely measured in the source corpus **[M]**.

End with the cheapest decisive pilot study.

## Prompt 8 — Design the real weighted directed benchmark the programme now needs

Design a publishable external benchmark on real weighted directed graphs.

It must compare:

- Tarjan/cut methods where applicable;
- betweenness;
- effective resistance or directed analogues where meaningful;
- overlap/local screens;
- Ollivier/directed curvature;
- spectral screens;
- process-specific outcome labels.

Include temporal train/test separation, perturbation/shock logs, recovery and failure outcomes, calibration, multiple graph constructions, sensitivity to weights/direction, and independent replication.

The benchmark must answer whether curvature-tail rankings predict anything operationally useful beyond simpler baselines.

Pre-register the result that would falsify the practical programme.

## Prompt 9 — Design a consequence-aware intervention contract

Combine graph intervention with the **Consequence Gap** methodology.

For a chosen domain, build three distinct networks:

1. the technical/process graph;
2. the authority/control graph;
3. the consequence-exposure graph.

Define who can authorize an intervention, who benefits, who bears downside, feedback latency, irreversibility, and private-payoff curvature.

Then formulate a governance Sentinel that can reject a technically attractive repair when its externalized consequence is unacceptable.

The output should include:

- a vector decision report, not one scalar score;
- abstention rules;
- audit evidence;
- rollback / reversal conditions;
- what evidence is required before automated action is allowed.

---

# Group IV — Research Frontier

## Prompt 10 — Derive the theory that the experiments now demand

Choose one of these open theoretical problems and develop it seriously:

- support-locality bounds for Ollivier curvature after remote edits;
- restricted submodularity classes despite Braess counterexamples;
- regret / miss-probability bounds for action shortlists;
- conditions under which spectral detection screens are safe for intervention selection;
- formal antifragility definitions for adaptive graph policies;
- vector certificates versus scalar resilience scores;
- delay-aware network fortification;
- dynamic unpeeling under graph drift.

Give definitions, at least one proposition/conjecture, a counterexample strategy, and the smallest experiment that could reject it.

## Prompt 11 — Interface this work with S.V.E. Verified Executable Knowledge and Phase/Clifford

Treat the graph/systemic-stress programme as a **different work** and build only justified interfaces.

Explore, without transferring evidential status:

- Detection/Selection Firewall ↔ graph screen/confirm/action separation;
- atomic graph edits ↔ transaction/rollback semantics;
- Sentinels ↔ named-shock and signal-preservation panels;
- negative-result memory ↔ rejected rewiring/repair lineage;
- `.antcolony`-style artifacts ↔ typed graph construction, certificates, shocks, edits, and provenance;
- Phase/Clifford numerics ↔ possible acceleration of spectral/JAD/streaming computations;
- Phase Algebra V “killer doctrine” ↔ research governance.

For every bridge classify it as:

**exact structural correspondence / engineering interface / analogy / speculative research proposal.**

Reject any bridge that merely sounds elegant.

## Prompt 12 — Design the strongest next paper or Stress Compiler experiment

Using the full synthesis and source notes, propose the single strongest follow-up paper.

It must contain:

- a precise title and abstract;
- one central hypothesis;
- a real weighted directed dataset or independently generated benchmark;
- strongest simple baselines;
- detector vs selector separation;
- process-specific outcome labels;
- shock and recovery measurements;
- no-action and placebo controls where repair is adaptive;
- consequence/governance fields if decisions affect people or institutions;
- pre-registered falsifiers;
- full code/seeds/data lineage;
- negative-result publication rules.

Prefer a project that could materially weaken the programme if it fails.

Finish with a staged path:

**replication → real-data falsifier → theory → independent audit → autonomous verified intervention**, and name the killer at every stage.


---

## Reviewer-integration addendum

When answering any prompt above, explicitly check five additional hypotheses introduced in v1.1:

- **Process polarity:** can the same intervention speed both desirable recovery and harmful spread?
- **Placebo-adjusted antifragility:** does the policy outperform matched random/no-action repair under the same shock stream, opportunity and intervention volume?
- **Dynamic repair-work ledger:** does continued intervention improve process outcomes or only move structural cost/Braess externality elsewhere?
- **Information asymmetry:** would attacker reconnaissance or defender partial observability change the optimal action ordering?
- **Latent multiplexing:** does an inferred hidden layer improve held-out stress/intervention prediction beyond the best one-layer null?

For engineering questions, also ask whether the proposed **Systemic Stress Compiler** can reproduce the existing experiments through one typed API without hidden domain-specific exceptions. If not, reject the compiler abstraction rather than hiding the mismatch.
