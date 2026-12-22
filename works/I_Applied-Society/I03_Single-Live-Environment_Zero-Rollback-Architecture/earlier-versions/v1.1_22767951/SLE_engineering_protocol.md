# SLE v1.1 — Stigmergic Engineering Protocol

This companion grounds the Single-Live-Environment model in day-to-day software-engineering roles.

## 1. Goal

Replace hidden coordination state with durable, queryable engineering state wherever practical. The protocol does **not** ban meetings. It makes routine status reconstruction asynchronous by default and escalates only unresolved human decisions.

## 2. Minimal engineering ledger

Every candidate branch should expose, at minimum:

```yaml
branch_id: ...
base_version: ...
owner: ...
intent: ...
risk_class: ...
affected_invariants: [...]
module_digest: ...
schema_version: ...
replay_capsule_version: ...
evidence:
  unit: ...
  shadow_diff: ...
  invariant: ...
  load: ...
  security: ...
open_questions: [...]
status: DRAFT | SHADOWING | QUARANTINED | CERTIFIED | STALE | PROMOTED | REJECTED
certificate: ...
```

## 3. Protocol roles

- **Scout** — opens a candidate and states the hypothesis.
- **Builder** — implements code, schema adapters and replay instrumentation.
- **Verifier** — produces evidence independently from the builder when policy requires.
- **Warden** — owns effect-class and release policy.
- **Historian** — ensures decisions/incidents/replay evidence remain reconstructible.
- **Operator** — owns trusted runtime, keys, dispatcher and infrastructure.

These are capability roles, not mandatory job titles. One engineer can hold several roles in a small system, except where risk policy requires independence.

## 4. Default workflow

```text
Scout declares intent
    -> Builder forks from canonical head
    -> live shadow execution begins
    -> evidence accumulates in ledger
    -> Verifier attaches findings
    -> Warden checks effect policy
    -> certificate issued
    -> CAS promotion
        -> success: branch becomes canonical
        -> fail: branch becomes STALE, replays, re-verifies
```

## 5. Meeting trigger

A synchronous meeting is requested only when an explicit `human_decision` trace exists, for example:

- product intent is ambiguous;
- two valid invariants conflict;
- a security incident changes the threat model;
- irreversible high-value actuation needs judgment;
- architecture ownership is disputed;
- social/ethical consequences cannot be reduced to a pre-declared machine policy.

Routine `what are you working on?`, `is staging ready?`, `who deployed?`, and `what failed?` questions should be answerable from the ledger.

## 6. Safety boundary

Human stigmergy decentralizes work coordination, not serialization. The canonical head remains an explicit linearization point. High-risk effects may require independent review even in a one-person technical stack through delayed/manual authorization.

## 7. Metrics

Evaluate this protocol empirically:

- meeting hours / engineer-week;
- handoff latency;
- unresolved-context blockers;
- rework from misunderstood intent;
- incident count and MTTR;
- artifact completeness;
- stale branch frequency;
- percentage of changes completed without synchronous status meetings.

The protocol is rejected if fewer meetings are purchased by more errors, slower recovery, or lower human understanding.
