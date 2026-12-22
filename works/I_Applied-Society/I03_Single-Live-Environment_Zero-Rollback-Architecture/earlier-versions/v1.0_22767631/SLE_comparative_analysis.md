# Single-Live-Environment (SLE) — Comparative Analysis and Core Invariants

This companion is supplied with the preprint:

**Single-Live-Environment (SLE): A Stigmergic, Zero-Rollback Architectural Paradigm for Production-Only Continuous Systems**  
Dr. Artiom A. Kovnatsky — Version 1.0 — 15 September 2026

## Single Live Loop

```text
[Client request]
      |
      v
[Ingress / correlation ID]
      |------------------------ shadow copy ----------------------.
      |                                                          |
      v                                                          v
[Stable worker]                                         [Candidate Wasm]
      |                                                          |
      v                                                          v
[Canonical proposed events]                         [Branch proposed events]
      |                                                          |
      '-----------------------> [Invariant Gate] <----------------'
                                   |       |
                              reject       certify
                                   |       |
                              [Drop]       v
                                      [Commit Certificate]
                                             |
                          .------------------+------------------.
                          v                                     v
                 [Canonical append]                    [Escrow release]
                                                               |
                                                               v
                                                        [External world]
```

## Comparative evaluation

| Criterion | Traditional Dev / Stage / Prod | GitOps / Blue-Green / Canary | Feature Flags | Durable Execution / Temporal-like | SLE |
|---|---|---|---|---|---|
| Environment footprint | Multiple long-lived environment copies | Usually multiple deployable revisions; can share a production cluster | One or more environments; code paths coexist | Workflow service + workers; environment strategy is orthogonal | One live semantic environment; candidate branches are ephemeral |
| Blast-radius containment | Primarily before production; production deployment can still be broad | Traffic percentage / replica subset limits exposure | Context or percentage targeting limits feature exposure | Workflow retry/history isolates orchestration failure, not arbitrary request-side effects | Candidate has no canonical write or irreversible actuator authority before certificate |
| State desynchronization risk | High if staging data/configuration drifts from production | Lower during production canary, but old/new revisions may mutate shared state | Flags reduce deploy coupling but not state-model drift | Durable history is authoritative for workflow state | Candidate shares live snapshot but writes only branch-local proposed events |
| Rollback latency | Build-, deploy-, and database-dependent | Traffic switch may be fast; data rollback may not be | Flag disable can be fast; already-applied state/effects remain | Replay, retry, and compensation semantics depend on workflow | Pre-commit rejection is branch discard; logical pointer operation is O(1) under stated assumptions |
| Time-to-signal | Staging dwell + promotion + production observation | Real-traffic signal after canary starts | Real-traffic signal once exposure starts | Signal follows workflow execution | Real-traffic shadow signal immediately after candidate activation |
| Irreversible effect control | Application-specific | Application-specific | Application-specific | Activities may call external systems; compensation is application-specific | Mandatory effect firewall + escrow for candidate Class-II operations |
| Replay fidelity | Depends on logs and test data | Usually observability-driven, not a complete replay contract | Not inherent | Core design feature for workflow history | Explicit replay capsule for request branch + nondeterministic observations |
| Primary cost | Environment duplication and promotion machinery | Progressive-delivery control and observability | Flag lifecycle/debt and targeting complexity | Workflow history, determinism constraints, service operation | Shadow compute, append-only storage growth, escrow delay, verifier complexity |

## Failure classes

| Class | Definition | Examples | SLE handling |
|---|---|---|---|
| Class I | Pure computation/logic fault; no externally authoritative mutation | panic, wrong branch result, invariant violation, bounded CPU/memory fault | trap isolate, discard branch, preserve evidence |
| Class II | Irreversible physical/organizational external effect | settled payment, SMS/email, actuator, non-reversible third-party mutation | candidate has no direct capability; mandatory delayed escrow |
| Class III | Conditionally reversible mutation | reservation, provisional booking, Saga step | explicit compensation/reservation graph and deadline |

## Core safety invariants

1. Canonical event records are append-only for application principals.
2. Candidate isolates do not possess Class-II actuator credentials.
3. Candidate state writes are branch/namespace constrained.
4. Every effect proposal carries branch provenance and an idempotency key.
5. Effect release requires a valid, non-revoked commit certificate.
6. Quarantine deadlines use a monotonic time source where available.
7. Module, schema, configuration, and verifier policy are content-addressed/versioned.
8. Nondeterministic observations needed for replay are captured; incomplete capture is reported explicitly.
9. Resource limits are enforced outside candidate control.
10. Shadow execution receives the same or stricter privacy/authorization policy as stable execution.

## Important non-claims

- SLE does **not** abolish testing; it removes the persistent staging deployment environment as the authoritative rehearsal surface.
- “Zero rollback” applies only before an irreversible effect escapes and before candidate events become canonical.
- O(1) logical reversion means changing a constant-size branch/prefix reference; rebuilding projections or caches can be non-constant.
- Wasm is a useful sandbox substrate, not a proof of perfect isolation.
- A single-node SLE prototype contains worker faults but is not highly available against host loss.
- A fixed 30 s escrow delay is only an example. The quarantine window must be effect-specific.
- Redis/Dragonfly should not be the sole authoritative escrow for high-value irreversible effects unless its durability semantics are explicitly accepted in the safety case.

## Minimal reference stack

| Layer | Candidate technology | Role |
|---|---|---|
| Ingress / shadow mirror | Envoy / Traefik | stable routing, correlation IDs, request mirroring |
| Event dissemination / replay | NATS JetStream | durable stream, replay, worker cursors |
| Authoritative state | PostgreSQL | append-only event table, branches, MVCC snapshots, durable outbox |
| Ephemeral compute | Wasmtime / Extism | AOT Wasm, pooling, hard resource ceilings, deny-by-default imports |
| Timer accelerator | Redis / Dragonfly (optional) | low-latency timer/index only; not necessarily authoritative |
| Effect dispatcher | Rust / Go service | sole holder of actuator credentials; validates certificate and idempotency |
| Observability | OpenTelemetry | branch comparison, replay evidence, correlation |
| Artifact integrity | content-addressed module store + signatures | module/config/policy digests |

## Central engineering rule

> **Observation authority may be broad; mutation authority must be earned.**
