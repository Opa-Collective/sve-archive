# PROMPTS — Single-Live-Environment (SLE) v1.3
## Human Study, Design, and Red-Team Companion

**Preprint:** *Single-Live-Environment (SLE): A Stigmergic, Zero-Rollback Architectural Paradigm for Production-Only Continuous Systems*  
**Version:** 1.3 — 15 September 2026

These prompts are designed for a **human reader** who wants to enter the paper quickly, then deepen from architecture to formal verification, cost, P2P/hybrid federation, organization design, and safety-critical boundaries.

Core invariant:

> **Observation authority may be broad. Mutation authority must be earned. Infrastructure authority must be replaceable.**

Secondary invariant:

> **Peer-to-peer connectivity does not imply peer-to-peer mutation authority.**

---

## Prompt 0 — Map the whole paper in one sitting

Read SLE v1.3 as one system, not as a list of technologies.

Explain in plain but technically precise English:
1. why SLE rejects a persistent staging environment as the primary semantic truth;
2. how live shadow-forking differs from ordinary canary deployment;
3. canonical history vs candidate branch;
4. Class I / II / III failures;
5. effect escrow and the quarantine window `tau`;
6. the Commit Certificate;
7. why pre-escape rejection can be zero-rollback while post-escape repair cannot;
8. stigmergy / necrophoresis / quorum sensing as concrete protocols;
9. CAS promotion and stale-branch replay;
10. Human Stigmergy and the engineering ledger;
11. Sovereign SLE Cells and P0/P1/P2 deployment profiles;
12. the Criticality Envelope: SHADOW / SUPERVISORY / DIRECT;
13. the P2P/hybrid extension;
14. the strongest falsifiers.

Separate clearly:
- formal invariants,
- implementation choices,
- economic hypotheses,
- organizational hypotheses,
- safety-critical restrictions,
- long-horizon research directions.

Do not convert hypotheses into demonstrated results.

---

## Prompt 1 — Explain SLE to a senior engineer in 10 minutes

Explain SLE to a senior backend/SRE engineer who knows Postgres, containers, queues, canaries, and event sourcing but has not read the paper.

Use one request as an example from ingress to:
`stable path + candidate fork -> proposed events -> invariant checks -> commit certificate -> effect escrow -> external world`.

Then state three reasons the design may fail in practice.

---

## Prompt 2 — Prove the zero-rollback claim and find its boundary

Formalize the pre-escape zero-rollback proposition.

Start from:

`S_{t+1} = f(S_t, e)`

and distinguish canonical log `L`, candidate branch `B_i`, proposed delta `Delta_i`, effects `O_i`, and commit certificate `C_i`.

Show exactly why rejecting a branch can be an O(1) metadata operation **only if**:
- canonical state never moved,
- external side effects never escaped,
- branch-local mutations are isolated.

Then provide counterexamples where rollback is not O(1) or is impossible.

---

## Prompt 3 — Classify a real service by entropy/failure class

Take this system:

> **[DESCRIBE SERVICE]**

Classify every operation as:
- Class I: computational/reversible;
- Class II: physically or externally irreversible;
- Class III: conditionally reversible/compensable.

For every Class II/III operation, specify:
- idempotency key,
- escrow policy,
- quarantine window,
- maximum acceptable latency,
- compensation path,
- who can issue/revoke a certificate.

Flag any operation that makes SLE unsuitable.

---

## Prompt 4 — Design the Effect Firewall

Design an Effect Firewall for **[DOMAIN]**.

The candidate code must not receive ambient network, payment, email, filesystem, actuator, or credential capabilities.

Produce:
1. a capability table;
2. a `propose_effect()` API;
3. escrow record schema;
4. certificate/revocation rules;
5. dispatcher crash/restart behavior;
6. idempotency semantics;
7. clock/partition behavior;
8. one exploit that would bypass a naïve implementation.

---

## Prompt 5 — Concurrent promotion and CAS

Two candidate branches were verified against the same canonical head `S_k`.

Design the exact promotion protocol so both cannot silently commit conflicting histories.

Include:
- expected parent hash/version;
- atomic CAS linearization point;
- stale-certificate invalidation;
- replay/rebase;
- conditions under which automatic merge is legal;
- conditions that require human arbitration.

---

## Prompt 6 — Human Stigmergy: can we remove status meetings?

Assume a team of **[N]** engineers.

Design an append-only Engineering Ledger that makes these reconstructible without a status meeting:
- intent,
- owner,
- current branch/head,
- risk/criticality,
- evidence,
- blockers,
- open questions,
- decisions,
- certificates,
- incidents,
- handoff state.

Then design a controlled study using:

`Pi_coord = (H_s, T_h, R_w, I_r, D_a)`

where meeting hours alone are never considered success.

State when a synchronous meeting is still mandatory.

---

## Prompt 7 — Cheapest honest One-Hill SLE

Design the cheapest P0 SLE for:
- users: **[N]**
- requests/day: **[R]**
- data growth/month: **[GB]**
- Class-II effects/day: **[E]**
- target RPO/RTO: **[TARGET]**

Default components:
- Linux,
- PostgreSQL authoritative history,
- optional NATS,
- reverse proxy,
- Wasmtime,
- lightweight monitoring,
- external encrypted backup.

Explain what fits on one Contabo-like VPS and what does not.

Do not call a one-node deployment highly available.

---

## Prompt 8 — Sovereignty-adjusted TCO

Compare:
1. managed cloud,
2. conventional self-hosting,
3. P0 SLE,
4. P1 two-provider SLE,
5. P2 federated SLE.

Use:

`C_total = C_compute + C_storage + C_traffic + C_ops + C_failure + C_exit`

and separately report:
- operator minutes/month,
- RPO/RTO,
- backup-restore success,
- shadow overhead,
- split-brain behavior,
- `T_exit`.

Use current public provider prices only if verified and date-stamped. Do not compare a bare VPS with a managed service as if capabilities were identical.

---

## Prompt 9 — P2P Observation Mesh

Design a permissioned P2P Observation Mesh across **[N]** SLE cells.

Peers may exchange:
- signed health,
- artifact digests,
- version/epoch,
- capacity,
- anomaly evidence.

Peers may **not** mutate one another.

Specify:
- identity/admission,
- signature scheme,
- freshness/expiry,
- anti-replay,
- revocation,
- gossip strategy,
- eclipse/equivocation detection,
- data minimization.

---

## Prompt 10 — P2P Verification Mesh

Extend Prompt 9 so peers independently replay or audit candidate evidence.

Compare:
- one central verifier,
- `q-of-n` same-model/same-stack peers,
- heterogeneous peers.

Measure:
- detection quality,
- correlated error,
- latency,
- bandwidth,
- false accusations,
- stale evidence,
- peer compromise.

The local cell must retain final commit authority.

---

## Prompt 11 — Hybrid local-authority / cloud-assist architecture

Design a hybrid system where:
- local/edge cell owns canonical state and local effect authority;
- peer mesh supplies independent evidence;
- cloud performs expensive analytics/training/batch optimization.

Now disconnect the cloud for **[duration]**.

State exactly which functions must continue locally, which may degrade, and which must stop.

If loss of cloud makes the local system unsafe, the claimed cloud optionality has failed.

---

## Prompt 12 — Cross-cell resource transaction without a global database

Two autonomous cells need to transfer **[water / food / inventory / reservation / capacity]**.

Design a cross-cell protocol using:
- local canonical histories,
- signed proposal packets,
- escrow/reservation,
- expiry,
- local commit certificates,
- compensation.

Do not use a global distributed transaction unless you can justify its failure model.

Explain why JSON + gossip is not automatically a CRDT.

---

## Prompt 13 — AI-agent infrastructure safety

Take an LLM agent that may call:
- email,
- payments,
- filesystem,
- SaaS APIs,
- code execution.

Convert it into SLE form:

`LLM -> proposal -> Wasm/policy -> semantic witnesses -> escrow -> certificate -> actuator`.

Identify silent semantic errors that structural invariants will miss.

Add independent witnesses for those errors.

---

## Prompt 14 — Municipal water: Shadow/Supervisory pilot

Design a hypothetical SLE pilot for a city water utility.

Allowed near-term roles:
- leak/anomaly detection,
- forecasting,
- pump-schedule proposals,
- maintenance prioritization,
- digital-twin comparison.

Requirements:
- local PLC/SCADA safety limits remain independently authoritative;
- WAN loss cannot remove safe local operation;
- SLE cannot directly actuate until a separate domain safety case exists.

List the measurements and decisive kill criteria.

---

## Prompt 15 — Food/water emergency logistics federation

Design a federation of municipalities, depots, warehouses, and transport hubs during a regional disruption.

Each cell owns local truth.

Exchange only signed:
- inventory,
- capacity,
- requests,
- commitments,
- provenance/evidence.

Model:
- stale reports,
- network partition,
- adversarial participant,
- fairness conflict,
- local vs global optimization.

Explain which problems are technical and which remain governance/political decisions.

---

## Prompt 16 — Space / delay-tolerant SLE

Design a SLE architecture for a remote spacecraft or planetary asset with intermittent communication.

Separate:
- onboard certified safety/fault-management kernel;
- experimental planning/analytics branch;
- delayed Earth verification;
- signed epochs/checkpoints;
- command escrow;
- replay capsules.

No Earth/cloud component may be required for immediate onboard safety.

---

## Prompt 17 — Nuclear facility: draw the forbidden boundary

Describe where SLE may be researched around a nuclear facility and where generic SLE must **not** be granted authority.

Potential research uses:
- read-only anomaly analytics,
- predictive maintenance,
- configuration verification,
- procedure rehearsal,
- diverse independent monitoring.

Then define why a general VPS/Wasm runtime is not a reactor-protection system and what a separate safety case would have to establish before any Direct-mode claim.

---

## Prompt 18 — Silent semantic corruption red team

Generate 25 failures where:
- schemas are valid,
- processes do not crash,
- capability rules are obeyed,
- but the business/physical decision is wrong.

Examples may include wrong interest, wrong dosage recommendation, wrong inventory priority, wrong pump setpoint proposal, biased allocation, stale world model.

For each:
`failure -> observable symptom -> independent witness -> quarantine rule -> unresolved uncertainty`.

---

## Prompt 19 — Formal verification study

Starting from the SLE TLA+ blueprints, formalize and model-check:
- no effect release without valid certificate;
- stale candidate cannot CAS-promote;
- one active write epoch per local authority domain;
- remote peer packet alone cannot mutate local canonical state;
- revoked/expired peer packets cannot authorize local effects;
- partition policy is explicit.

Produce counterexample traces for any failed invariant.

---

## Prompt 20 — Benchmark SLE against existing paradigms

Implement the same small order-processing service under:
1. traditional Dev/Stage/Prod;
2. canary + feature flags;
3. durable execution;
4. SLE.

Inject identical faults.

Measure:
- time-to-real-signal,
- escaped effects,
- p50/p99 overhead,
- storage amplification,
- operator interventions,
- rollback/repair effort,
- meeting/release coordination time,
- RPO/RTO,
- `T_exit`,
- P2P reconciliation overhead if enabled.

Publish negative results.

---

## Prompt 21 — Reviewer #2 / kill the project

Assume SLE is a bad idea.

Construct the strongest case that:
- staging catches faults live shadowing cannot;
- live traffic creates privacy/security risk;
- shadow compute costs erase savings;
- effect latency is unacceptable;
- append-only state becomes operationally painful;
- verifier correlation creates false safety;
- Human Stigmergy causes social/context loss;
- self-hosting operator burden dominates cloud savings;
- P2P increases attack surface and inconsistency;
- critical-infrastructure use is inappropriate.

Then design the smallest experiments capable of killing each central claim.

---

## Prompt 22 — Prior-art and claim-boundary audit

Read the full preprint and classify every major statement as one of:
- existing mechanism,
- SLE composition/contract,
- formal proposition under assumptions,
- implementation recommendation,
- economic hypothesis,
- organizational hypothesis,
- speculative application,
- prohibited overclaim.

Flag anything that sounds stronger than the evidence supports.

---

## One-line study map

> **See reality early. Fork cheaply. Preserve history. Escrow consequences. Earn authority. Keep local survival local. Share evidence before sharing control.**
