# SLE v1.2 — Stigmergic Engineering and Cell Operations Protocol

## 1. Goal

Replace hidden coordination state with durable, queryable engineering state wherever practical, while extending the same principle to infrastructure operations.

> **Development is a branch, coordination is a trace, authority is a capability, and infrastructure is a reproducible artifact.**

The protocol does not ban meetings. It makes routine status reconstruction asynchronous and escalates only unresolved human judgment.

## 2. Engineering ledger

Every candidate branch should expose:

```yaml
branch_id: ...
base_version: ...
owner: ...
intent: ...
risk_class: ...
affected_invariants: [...]
module_digest: ...
signature: ...
schema_version: ...
host_generation: ...
replay_capsule_version: ...
evidence:
  unit: ...
  shadow_diff: ...
  invariant: ...
  load: ...
  security: ...
  supply_chain: ...
open_questions: [...]
status: DRAFT | SHADOWING | QUARANTINED | CERTIFIED | STALE | PROMOTED | REJECTED
certificate: ...
```

## 3. Capability roles

- **Scout** — opens a candidate and states the hypothesis.
- **Builder** — implements code/schema/replay hooks.
- **Verifier** — produces evidence independently when policy requires.
- **Warden** — owns effect-class/release policy.
- **Historian** — preserves evidence, decisions, incidents, and compatibility maps.
- **Operator** — owns trusted runtime, keys, dispatcher, canonical storage.
- **Cell Steward** — owns host generation, backup/restore evidence, replication freshness, and exit drills.
- **Witness** — participates only in fencing/authority decisions; cannot fabricate application evidence or become an application writer merely because it observes failure.

One person may hold several roles in a small system. High-risk effects may require role separation.

## 4. Default change flow

```text
Scout declares intent
 -> Builder forks from canonical head
 -> signed artifact admitted
 -> live shadow execution
 -> evidence accumulates
 -> Verifier attaches findings
 -> Warden checks effect policy
 -> certificate issued
 -> CAS promotion
      success -> canonical
      fail    -> STALE -> replay -> reverify
```

## 5. Default infrastructure flow

```text
host spec change
 -> build new cell generation
 -> join as non-authoritative/warm
 -> restore/replicate canonical history
 -> run health + invariant + replay suite
 -> acquire fenced authority epoch
 -> switch ingress
 -> retire/upgrade old cell
```

No in-place substrate mutation should be the only safe path for high-risk host changes.

## 6. Meeting trigger

Synchronous meeting only when an explicit `human_decision` trace exists, e.g.:

- product intent ambiguous;
- two valid invariants conflict;
- security incident changes threat model;
- policy/ethics issue has no executable rule;
- irreversible high-value action requires authority;
- split-brain/failover decision cannot be automated safely;
- provider exit changes legal/compliance obligations.

## 7. Operational evidence

Every production cell should retain:

- last successful backup timestamp;
- last successful restore drill;
- measured RPO/RTO;
- replication lag;
- current authority epoch/lease owner;
- last provider-exit drill and `T_exit`;
- host spec digest;
- accepted signing keys/builders;
- latest invariant suite result.

## 8. Coordination metrics

Measure:

- meeting hours / engineer-week;
- median artifact-only handoff latency;
- blocked work caused by missing context;
- stale-decision rate;
- incident/rework change;
- operator minutes/month;
- failover operator actions;
- restore drill duration;
- `T_exit`.

Meeting reduction is a success only when context loss and operational risk do not increase.
