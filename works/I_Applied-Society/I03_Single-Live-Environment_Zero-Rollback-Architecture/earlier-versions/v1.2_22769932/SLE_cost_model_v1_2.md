# SLE v1.2 — Sovereignty-Adjusted Cost Model

Pricing snapshot date: **2026-09-15**. Verify before procurement.

## 1. Cost function

Monthly list price is not a systems metric.

```text
C_total = C_compute
        + C_storage
        + C_traffic
        + C_ops
        + C_failure
        + C_exit
```

Definitions:

- `C_compute` — CPU/RAM/host charges;
- `C_storage` — canonical disk, snapshots, backup, archive;
- `C_traffic` — internet egress, private networking, gateway processing;
- `C_ops` — operator labor and on-call burden;
- `C_failure` — expected downtime/data-loss/business impact;
- `C_exit` — migration/rebuild/retraining/documentation cost required to leave a provider.

A €7 VPS can be more expensive than a managed service if it consumes enough engineering time. A managed cloud can be more expensive than a portable cell if control-plane sprawl, data transfer, and exit work dominate.

## 2. Public-price snapshot

| Primitive | Published price / capacity | Source | Important caveat |
|---|---:|---|---|
| Contabo Cloud VPS 20 | €7/mo; 6 vCPU; 12 GB RAM; 100 GB NVMe; 32 TB traffic | https://contabo.com/en/pricing/ | Region/tax/add-on rules apply. |
| Contabo Cloud VPS 30 | €14/mo; 8 vCPU; 24 GB RAM; 200 GB NVMe; 32 TB traffic | https://contabo.com/en/pricing/ | Not HA by itself. |
| Hetzner CX33 DE/FI | €8.49/mo excluding VAT and IPv4 | https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/ | Price adjustment effective 2026-06-15. |
| Backblaze B2 | starts $6.95/TB-month; first 10 GB free; up to 3x stored volume free egress under published terms | https://www.backblaze.com/cloud-storage/pricing | Backup/object storage, not compute consensus. |
| AWS public IPv4 | $0.005/hour per in-use or idle public IPv4 | https://aws.amazon.com/vpc/pricing/ | Not charged for every public address type; architecture dependent. |
| AWS NAT Gateway, Ohio example | $0.045/hour + $0.045/GB processing | https://aws.amazon.com/vpc/pricing/ | NAT Gateway is optional; standard data-transfer charges may also apply. |
| AWS EC2 internet egress | 100 GB/month free aggregate; then $0.09/GB first 10 TB in published tier | https://aws.amazon.com/ec2/pricing/on-demand/ | Region/service rules apply. |

This is **not an apples-to-apples price benchmark**. Managed AWS services purchase real control-plane, availability, automation, support, and compliance capabilities. The SLE hypothesis is that some small services can reproduce the subset they actually need with a smaller, inspectable cell.

## 3. Reference profiles

### P0 — One-Hill

Typical fixed compute example:

```text
1 x Contabo VPS 20: €7/mo list price
+ independent backup
+ DNS/domain
+ operator time
```

Claims:
- lowest fixed compute footprint;
- no host-level HA;
- restore-based RTO.

### P1 — Two-Hill

Illustrative compute-only pair:

```text
Contabo VPS 20: €7.00/mo
Hetzner CX33:   €8.49/mo excl. VAT/IPv4
--------------------------------------
Compute list:  €15.49/mo before provider-specific taxes/add-ons
```

This arithmetic does **not** price equivalent managed-cloud durability or operator work. It only demonstrates that independent small compute domains can have low fixed list prices.

### P2 — Federated

```text
P1
+ small independent witness/fencing domain
+ independent encrypted backup
```

Do not claim HA unless split-brain, backup restore, and failover have been tested.

## 4. Exit metric

```text
T_exit = time(service healthy on unrelated provider)
       - time(exit drill begins)
```

Report:

- provider exited from;
- provider rebuilt on;
- data size;
- RPO achieved;
- RTO achieved;
- manual undocumented steps;
- secrets/key recovery method;
- DNS/ingress switching time;
- invariant suite result.

## 5. Benchmark record

```yaml
workload:
  rps: ...
  stored_canonical_gb: ...
  monthly_egress_gb: ...
  shadow_fraction: ...
  effects_per_second: ...
slo:
  availability: ...
  rpo: ...
  rto: ...
profile: P0 | P1 | P2
cost_monthly:
  compute: ...
  backup: ...
  traffic: ...
  managed_services: ...
  operator_hours: ...
failure_tests:
  total_host_loss: PASS | FAIL
  provider_partition: PASS | FAIL
  stale_writer_fenced: PASS | FAIL
  backup_restore: PASS | FAIL
portability:
  T_exit_minutes: ...
  hidden_provider_steps: ...
```

## 6. Decisive economic falsifier

The self-hosted/frugal claim fails for a target workload if, at equivalent SLO/security/durability, measured:

```text
C_total(Sovereign SLE Cell) >= C_total(managed reference)
```

and the SLE cell provides no compensating portability, observability, latency, or research advantage.
