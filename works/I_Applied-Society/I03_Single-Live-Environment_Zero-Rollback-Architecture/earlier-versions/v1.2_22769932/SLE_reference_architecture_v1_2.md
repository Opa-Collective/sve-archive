# SLE v1.2 — Sovereign Cell Reference Architecture

## Purpose

Version 1.2 extends Single-Live-Environment from an application-runtime contract into a **reconstructible infrastructure cell**. The goal is not "anti-cloud" deployment. The goal is **cloud optionality**: managed infrastructure is used only when it improves the declared quality/cost frontier, while the service remains portable enough that no provider-specific control plane becomes part of the system's semantic identity.

> **A production system should be small enough to understand, redundant enough to survive its declared failures, explicit enough to rebuild, and portable enough that no infrastructure provider becomes part of its ontology.**

## 1. Truth hierarchy

```text
AUTHORITATIVE
    PostgreSQL / event history / commit certificates / effect escrow
                     |
                     v
DERIVED, REBUILDABLE
    NATS / projections / worker cursors / caches / timer acceleration
                     |
                     v
DISPOSABLE
    shadow buffers / telemetry / tmpfs / candidate-local scratch
```

Rules:

1. Canonical WAL, commit certificates, and Class-II escrow never depend solely on RAM/tmpfs.
2. NATS is allowed to be a durable dissemination medium, but a small SLE should not create two unrelated canonical histories unless the consistency contract says which wins.
3. Redis/Dragonfly is optional acceleration, not the sole truth for irreversible effects.
4. Asynchronous durability may be used for disposable evidence, not silently for canonical business commits.

## 2. "Docker for organs; Wasm for ants"

Long-lived infrastructure organs:

- PostgreSQL;
- NATS JetStream when justified;
- reverse proxy / ingress;
- metrics and alerting;
- backup agent.

These may be managed by systemd, rootless Podman/Docker, or a declarative host system.

Short-lived speculative workers are Wasm candidates:

```text
                    SLE CELL
+----------------------------------------------------+
| Postgres | NATS | Proxy | Metrics | Backup Agent   |
|----------------------------------------------------|
|                  Wasmtime host                     |
|       [ant] [ant] [ant] [ant] [ant] ...            |
|       cheap, isolated, capability-bounded           |
+----------------------------------------------------+
```

No fixed universal startup/memory numbers are assumed. Lifecycle cost is a benchmark variable.

## 3. Deployment profiles

### P0 — One-Hill Cell

```text
Users -> Cell A -> encrypted off-machine backup
```

Use when:
- service is small;
- short restore downtime is acceptable;
- the goal is a falsifiable prototype or low-cost production service.

Claims:
- worker fault containment: yes;
- host high availability: no;
- recovery requires reprovision/restore.

### P1 — Two-Hill Cell

```text
                 Users
                   |
             active ingress
                   |
              +----v----+
              | Cell A  |
              | ACTIVE  |
              +----+----+
                   |
          signed replication
                   |
              +----v----+
              | Cell B  |
              | WARM    |
              +---------+
```

Cell B should be at an unrelated provider/failure domain. Failover must be **fenced**; DNS movement alone is not write authority.

### P2 — Federated Colony

```text
                  +---------+
                  | Witness |
                  +----+----+
                       |
                 epoch / lease
                 /           \
        +-------v---+     +---v-------+
        |  Cell A   |<--->|  Cell B   |
        | Provider A| repl| Provider B|
        +-----+-----+     +-----+-----+
              \                 /
               \               /
                +------v-------+
                | Backup Vault |
                | Provider C   |
                +--------------+
```

The witness can be tiny. It need not store the full canonical history. Its minimal role is preventing two cells from owning the same authoritative write epoch.

## 4. Frugal Fault Tolerance

SLE v1.2 defines:

> **Frugal fault tolerance = the minimum independent redundancy sufficient for the declared failure model.**

It is not "maximum replicas everywhere".

Declare explicitly:

- failure domains covered;
- RPO target;
- RTO target;
- partition policy;
- witness-loss policy;
- backup retention;
- restoration procedure;
- exit-portability target.

## 5. Writer fencing

A writer token is bound to an authority epoch:

```text
lease = (cell_id, epoch, expires_at, witness_proof)
```

Canonical writes are accepted only when:

```text
lease.cell_id == caller
AND lease.epoch == canonical_epoch
AND authoritative_time < expires_at
AND witness_proof is valid
```

A stale writer from an old epoch is rejected even if its process is still alive.

Two nodes without an independent fencing path are **not consensus**. On ambiguous partition, prefer manual promotion or fail-closed behavior over dual writers.

## 6. Substrate boundary

Application SLE can live-shadow application mutations. It cannot safely shadow the only copy of:

- the kernel;
- the physical disk;
- the filesystem implementation;
- the host boot chain;
- the hypervisor beneath itself;
- the only database major-version substrate.

Therefore:

> **Single Live Environment does not imply Single Physical Substrate.**

A second live cell is not staging. It is a production member that can temporarily own ingress while another cell's substrate changes.

## 7. Infrastructure as Verified State

The cell should be reconstructible from a versioned host specification:

```text
Repository
  -> OS / package declaration
  -> firewall
  -> service units / containers
  -> image/module digests
  -> DB schema
  -> SLE policy
  -> restore procedure
  -> health/invariant suite
```

Suitable implementation families include NixOS, cloud-init, Ansible, and OpenTofu. SLE does not mandate a tool.

The empirical invariant is stronger than the tool choice:

> A new unrelated VPS can be built from repository + externally held secrets/keys + backed-up canonical history.

## 8. Observability

Self-reported health is useful but insufficient for host-level availability.

Recommended hierarchy:

- local systemd/journald and service metrics;
- local Prometheus/VictoriaMetrics when justified;
- external probe from Cell B to Cell A and vice versa;
- witness/third observer detects disagreement and replication staleness.

A cell should not be the sole authority on whether the cell itself exists.

## 9. Supply-chain admission

Minimum Wasm/module evidence:

```text
source revision
compiler/builder identity
lockfile/dependency state
SHA-256 digest
signature
policy version
```

Runtime admission:

```text
hash matches
AND signature valid
AND builder/key allowed
AND policy compatible
```

SBOM and Sigstore/cosign provenance are optional stronger layers.

## 10. Exit portability

Define:

```text
T_exit = elapsed time from exit-drill start
         until the service is healthy on an unrelated provider
```

The drill may use only:

- repository artifacts;
- externally recoverable secrets/keys;
- backups / canonical history.

Undocumented provider-console actions count against portability.

## 11. Cell passport

```text
Pi_cell = (C, R, F, E, O, X)
```

Where:

- `C` — cost efficiency;
- `R` — recovery performance (RPO/RTO);
- `F` — independent failure-domain coverage;
- `E` — resource/energy efficiency where measurable;
- `O` — operator burden;
- `X` — exit portability.

It is a vector, not a scalar leaderboard.

## 12. Core v1.2 sentence

> **Observation authority may be broad; mutation authority must be earned; infrastructure authority must be replaceable.**
