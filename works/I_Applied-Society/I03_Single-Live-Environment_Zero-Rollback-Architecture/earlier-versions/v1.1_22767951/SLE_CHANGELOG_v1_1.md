# SLE v1.1 — Changelog

Version 1.1 strengthens the v1.0 architecture without changing the core thesis.

## Added

- Explicit CAS/OCC protocol for concurrent candidate promotion.
- Stale-candidate replay/reverification rule; no silent concurrent merge.
- Authoritative-time and fail-closed partition semantics for effect escrow.
- Human stigmergy / engineering-ledger model.
- Protocol roles: Scout, Builder, Verifier, Warden, Historian, Operator.
- Empirical metrics for meeting reduction, handoff latency, rework and coordination failures.
- Expand–verify–contract schema-evolution contract.
- Normative WIT host ABI sketch with no ambient network/actuator capabilities.
- TLA+ safety blueprint and TLC configuration companion.
- PostgreSQL reference DDL with append-only trigger, RLS, privileges, outbox and CAS head.
- New falsifiers for concurrent promotion, clock skew/partitions and human coordination.
- Research horizon H9: Stigmergic Engineering Organization.

## Tightened claims

- “One environment” no longer implies `1.0x` infrastructure cost.
- Live traffic is described as higher-fidelity evidence, not “absolute” test fidelity.
- Public disclosure is described as evidentiary publication, not a legal patent guarantee.
- “Meetingless” is explicitly a default coordination mode, not a prohibition on meetings.
