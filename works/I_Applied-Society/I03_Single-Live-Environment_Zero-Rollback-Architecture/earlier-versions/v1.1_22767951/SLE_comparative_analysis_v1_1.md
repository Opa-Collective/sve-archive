# Single-Live-Environment (SLE) v1.1 — Comparative Analysis and Core Invariants

Companion to:

**Single-Live-Environment (SLE): A Stigmergic, Zero-Rollback Architectural Paradigm for Production-Only Continuous Systems**  
Dr. Artiom A. Kovnatsky — Version 1.1 — 15 September 2026

## Central rule

> **Observation authority may be broad; mutation authority must be earned.**

SLE removes persistent fidelity-seeking deployment environments as the primary semantic validation target. Candidate code sees live inputs but initially receives only branch-local mutation authority and no direct irreversible actuator capability.

## Single Live Loop

```text
[Real request]
     |
     v
[Ingress + correlation ID]
     |---------------- shadow fork -------------------.
     |                                                |
     v                                                v
[Stable path]                                  [Candidate isolate]
     |                                                |
     v                                                v
[Canonical event proposal]                    [Branch-local proposal]
     |                                                |
     '----------------> [Verification gate] <---------'
                           |             |
                         reject        certify
                           |             |
                           v             v
                    [Quarantine]   [Commit Certificate]
                                         |
                          .--------------+--------------.
                          v                             v
                 [CAS canonical head]          [Effect Escrow]
                                                        |
                                             release only after
                                         certificate + tau + policy
                                                        |
                                                        v
                                                [External world]
```

## Comparative evaluation

| Criterion | Traditional Dev / Stage / Prod | GitOps / Blue-Green / Canary | Feature Flags | Durable Execution / Temporal-like | SLE v1.1 |
|---|---|---|---|---|---|
| Environment footprint | Multiple long-lived semantic copies | Multiple revisions, often in one cluster | Code paths coexist; environment model remains separate | Orthogonal to deployment topology | One live semantic environment; extra shadow compute/log/escrow still consumes resources |
| Production fidelity | Conditional on staging fidelity | High once canary receives live traffic | High once flag is exposed | Depends on workflow traffic | Candidate observes live traffic/state from activation time; this is higher fidelity, not omniscience |
| Blast-radius containment | Primarily before production | Limited by percentage/replicas | Limited by targeting | Workflow retry/history containment | Candidate lacks canonical write and Class-II actuator authority until certified |
| State desynchronization | Common across copied environments | Lower, but old/new revisions may mutate shared state | Flags do not solve data-model drift | Durable history is authoritative for workflow state | Same live snapshot; proposed state lives in branch-local immutable history |
| Concurrent promotion | Release/process dependent | Multiple revisions can race on shared state | Flag combinations can interact | Workflow concurrency explicit | Canonical-head CAS provides one linearization point; stale branch must replay/reverify |
| Rollback latency | Deploy/database dependent | Traffic switch may be fast; data effects remain | Flag disable may be fast; effects remain | Retry/replay/compensation | Rejected pre-commit branch is discarded; O(1) is a pointer/metadata claim only |
| Irreversible effects | App-specific | App-specific | App-specific | Activity/compensation-specific | Mandatory capability firewall + durable effect escrow for candidate Class-II operations |
| Clock/partition handling | Deployment dependent | Platform dependent | Platform dependent | Workflow-system dependent | Candidate clocks never release effects; high-risk partition policy is fail-closed |
| Human coordination | Environment/release handoffs often require sync | Rollout state still creates coordination points | Flag ownership/lifecycle requires coordination | Runbooks/workflow ownership | Intent, evidence, questions, ownership, incidents and certificates are durable traces; status meetings are optional |
| Time-to-signal | Staging dwell + promotion + production | Signal begins at canary exposure | Signal begins at flag exposure | Signal follows workflow execution | Shadow signal begins immediately after candidate activation |
| Replay | Depends on logs/test data | Usually observability-driven | Not inherent | First-class workflow history | Explicit request replay capsule + versioned module/schema/config/policy |
| Main new cost | Duplicate environments | Delivery control + observability | Flag debt | History + determinism constraints | Shadow compute, append-only growth, escrow latency, verifier quality, engineering-ledger discipline |

## Concurrent promotion rule

Let the canonical head be:

```text
h = (version, event_prefix, digest)
```

Every candidate stores its `base_version` and `base_digest`. Promotion is an atomic compare-and-swap. If two certified candidates started from the same head, only one wins. The other is **STALE** and must replay on the new canonical head and be re-certified.

Automatic merge is allowed only when the system has an explicit commutativity/invariant contract for the proposed event batches.

## Effect-release rule

An irreversible effect is releaseable only if all are true:

```text
certificate_valid(effect)
AND NOT revoked(effect)
AND authoritative_time >= release_at(effect)
AND exact branch/module/policy digest matches
```

The quarantine interval is a **minimum hold-off**, not a promise that every fault will be detected before the deadline. For high-risk effects, partition or uncertain certificate freshness delays release.

## Human stigmergy

### Protocol roles

| SLE role | Typical mapping | Can do | Cannot do by default |
|---|---|---|---|
| Scout | product/developer | open a branch, declare hypothesis/risk | self-promote merely from local confidence |
| Builder | developer/platform | implement candidate, schema adapters, replay hooks | direct Class-II actuation |
| Verifier | QA/SRE/security/domain reviewer | attach invariant, replay, differential, load evidence | rewrite history/evidence |
| Warden | SRE/security/risk | set effect policy, quorum, revocation | fabricate positive evidence |
| Historian | tooling/platform | preserve provenance, decisions, incidents, compatibility maps | centralize all work dispatch |
| Operator | platform/infrastructure | run trusted host/ledger/dispatcher | bypass ordinary branch policy |

Small teams may combine roles. High-risk effects may require separation of duties or independent verification.

### Engineering ledger trace types

```text
intent
branch
ownership
evidence
question
certificate
rejection
incident
decision
```

The goal is **meetingless by default, not meetingless by dogma**. A meeting is justified when an unresolved trace explicitly requires human judgment: ambiguous product intent, conflicting safety requirements, security incidents, policy/ethics questions, or high-value irreversible decisions.

## Core safety invariants

1. Candidate runtime cannot update/delete canonical business events.
2. Candidate runtime does not possess raw Class-II actuator credentials.
3. Candidate writes are branch-scoped and parent-versioned.
4. Effect proposals have branch provenance and idempotency keys.
5. Effect release requires a valid, non-revoked certificate bound to branch/module/policy.
6. Candidate-local wall clocks do not determine release.
7. Concurrent promotion has one observable CAS linearization point.
8. Stale certificates cannot become current after a head change.
9. Module, schema, config, verifier policy and dependency adapters are versioned/content-addressed.
10. Replay incompleteness is surfaced explicitly.
11. Resource quotas are enforced outside the guest.
12. Shadow execution uses equal or stricter privacy/authorization rules.

## Schema evolution

SLE does not mean a single mutable schema. Recommended flow:

```text
EXPAND -> LIVE SHADOW VERIFY -> DUAL READ/UPCAST -> PROMOTE -> QUIESCENCE -> CONTRACT
```

Historical events remain immutable. Destructive schema contraction is treated as a separately certified structural effect with backup/recovery evidence and a quiescence horizon.

## Important non-claims

- SLE does not abolish testing, fuzzing, model checking, simulation, or hardware labs.
- Live production traffic is higher-fidelity evidence, not an absolute representation of all future failures.
- One semantic environment does not imply `1.0x` infrastructure cost; shadow compute, logs and replication cost resources.
- Zero rollback is conditional and pre-escape. After an irreversible effect has been released, compensation/forward repair may be the only option.
- O(1) means a constant-size logical head/pointer transition, not constant-time cache/materialized-view rebuild.
- Wasm is a containment substrate, not perfect isolation.
- A single VPS is a valid falsifiable prototype, not high availability.
- Human stigmergy does not imply that all meetings are waste.
- A timestamped public preprint documents public disclosure; it is not itself a legal guarantee of patent priority or non-patentability.

## v1.1 engineering companions

- `sle_runtime.wit` — narrow Wasm Component Model host ABI.
- `SLE.tla` / `SLE.cfg` — finite-state TLA+ safety blueprint.
- `sle_schema.sql` — PostgreSQL append-only, RLS/trigger, durable outbox and CAS reference DDL.
- `SLE_engineering_protocol.md` — practical human-stigmergy workflow.

## Evaluation additions

In addition to escaped effects, state divergence, latency, replay and storage metrics, v1.1 proposes measuring:

- CAS-stale candidate rate and revalidation cost;
- effect-release delay under clock skew/partition injection;
- meeting hours per engineer-week;
- median artifact-only handoff latency;
- percentage of blocked work caused by missing context;
- stale-decision rate;
- rework/incident change after replacing routine status sync with ledger artifacts.

## Central implementation sentence

> **Development is a branch, not an environment; coordination is a trace, not a meeting; authority is a capability, not an assumption.**
