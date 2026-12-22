# I03 · Single-Live-Environment (SLE): A Stigmergic, Zero-Rollback Architectural Paradigm for Production-Only Continuous Systems

> Production-only architecture: capability promotion and commit certificates instead of staging environments.

| | |
|---|---|
| Track | I · Education, Science Policy & Applied System Design |
| Original DOI, latest version | [10.5281/zenodo.22770234](https://doi.org/10.5281/zenodo.22770234) (v1.3, 2026-09-15) |
| Concept DOI, all versions | [10.5281/zenodo.22767630](https://doi.org/10.5281/zenodo.22767630) |
| First published on Zenodo | 2026-09-15 |
| Zenodo usage on 2026-12-18 | 102 views · 103 downloads |
| Keywords | distributed systems; fault tolerance; testing in production; event sourcing; WebAssembly; Wasmtime; shadow traffic; canary deployment; feature flags; immutable systems; deterministic replay; durable execution; side-effect isolation; transactional outbox; Sagas; production engineering; continuous delivery; stigmergy; fault containment; NATS JetStream; PostgreSQL; software architecture; prior art; TLA+; continuous verification; WIT; optimistic concurrency control; compare-and-swap; row-level security; engineering coordination; asynchronous teams; cross-provider failover; sovereign computing; cloud optionality; self-hosting; split-brain prevention; fencing; disaster recovery; infrastructure as code; provider portability; exit portability; total cost of ownership; edge computing; human stigmergy; SRE; Systemic Verification Engineering; AI agents; operational technology; ormal methods |

## Files

- `I03_Single-Live-Environment_Zero-Rollback-Architecture_v1.3.pdf`
- `earlier-versions/v1.0_22767631/I03_v1.0_SLE_Single_Live_Environment_PREPRINT_v1_0.pdf`
- `earlier-versions/v1.0_22767631/SLE_PRIOR_ART_MANIFEST.txt`
- `earlier-versions/v1.0_22767631/SLE_Single_Live_Environment_PREPRINT_v1_0.tex`
- `earlier-versions/v1.0_22767631/SLE_comparative_analysis.md`
- `earlier-versions/v1.1_22767951/I03_v1.1_SLE_Single_Live_Environment_PREPRINT_v1_1.pdf`
- `earlier-versions/v1.1_22767951/SLE_CHANGELOG_v1_1.md`
- `earlier-versions/v1.1_22767951/SLE_PRIOR_ART_MANIFEST_v1_1.txt`
- `earlier-versions/v1.1_22767951/SLE_Single_Live_Environment_PREPRINT_v1_1.tex`
- `earlier-versions/v1.1_22767951/SLE_Zenodo_Package_v1_1.zip`
- `earlier-versions/v1.1_22767951/SLE_comparative_analysis_v1_1.md`
- `earlier-versions/v1.1_22767951/SLE_engineering_protocol.md`
- `earlier-versions/v1.2_22769932/I03_v1.2_SLE_Single_Live_Environment_PREPRINT_v1_2.pdf`
- `earlier-versions/v1.2_22769932/SLE_Zenodo_Package_v1_2.zip`
- `earlier-versions/v1.2_22769932/SLE_cost_model_v1_2.md`
- `earlier-versions/v1.2_22769932/SLE_engineering_protocol_v1_2.md`
- `earlier-versions/v1.2_22769932/SLE_reference_architecture_v1_2.md`
- `supplementary/PROMPTS.md`
- `supplementary/SLE_Zenodo_Package_v1_3.zip`

`zenodo-original/` holds the original Zenodo description and full metadata of every version, unchanged.

## Versions

| Version | Published | DOI |
|---|---|---|
| v1.0 | 2026-09-15 | [10.5281/zenodo.22767631](https://doi.org/10.5281/zenodo.22767631) |
| v1.1 | 2026-09-15 | [10.5281/zenodo.22767951](https://doi.org/10.5281/zenodo.22767951) |
| v1.2 | 2026-09-15 | [10.5281/zenodo.22769932](https://doi.org/10.5281/zenodo.22769932) |
| v1.3 | 2026-09-15 | [10.5281/zenodo.22770234](https://doi.org/10.5281/zenodo.22770234) |

## Related works in this archive

- **I01** Academy v5.0: AI That Teaches Students Not to Need AI
- **I02** The Academy as a Lighthouse for Humanity
- **I04** SVE VALOR: Ethical Stadium Combat Promotion, 1+3+1 Divisions, and ASCENSION

## Original Zenodo description (latest version, verbatim text)

[wAI ~ wErrors]

«All models are wrong, but some are useful.» — George E. P. Box (1976)

Single-Live-Environment (SLE) is a systems architecture proposal for collecting correctness evidence from live production inputs without granting unverified code direct authority over canonical state or irreversible external effects. The design removes the persistent staging environment as the primary semantic validation target and replaces environment promotion with capability promotion.

Candidate code executes in capability-bounded ephemeral branches against immutable snapshots of live state. Proposed state changes remain non-canonical until a Commit Certificate succeeds. Irreversible effects such as payments, messages, remote API calls, or physical actuation are routed through a durable Side-Effect Escrow and cannot escape solely because candidate code requested them. Under explicit assumptions, rejection before state promotion/effect escape requires no destructive state rollback: the canonical pointer never moved and the external world was not mutated.

Version 1.3 extends the architecture in five directions. First, it adds a graded Criticality Envelope with SHADOW, SUPERVISORY, and DIRECT authority modes and makes clear that high-consequence operational technology must retain independent domain-qualified safety kernels. Second, it provides a hypothetical application atlas ranging from one-person SaaS and AI agents to food/water logistics, municipal water, emergency resource allocation, space operations, and nuclear safety analytics. Third, it formalizes the organizational hypothesis of Human Stigmergy: status/release coordination becomes a queryable engineering ledger and reduced meeting time counts as a benefit only when rework, incidents, handoff quality, and unresolved architectural decisions do not worsen. Fourth, it develops Sovereign SLE Cells, frugal fault tolerance, cloud optionality, measured provider-exit time, and sovereignty-adjusted total cost. Fifth, it introduces a permissioned P2P/hybrid extension that separates observation, verification, coordination, and authoritative mutation. Cells may exchange signed evidence, health, artifact, and resource-intent packets while retaining local canonical truth and local effect authority; cloud/central compute may assist without becoming required for safe local survival.

The preprint includes formal invariants, comparison tables, deployment profiles, live-shadow and effect-escrow models, concurrency/CAS rules, criticality/failure taxonomies, TLA+ blueprints, Wasm host-ABI constraints, PostgreSQL append-only/outbox references, P2P/hybrid guidance, decisive falsifiers, and a staged research program.

Short description

A production-only continuous-systems architecture in which live candidate code can observe real production entropy but must earn mutation authority through isolated branches, explicit evidence, commit certificates, and side-effect escrow; v1.3 adds criticality-gated use cases and permissioned P2P/hybrid federation.

 

Selected related works / references

- 
Garcia-Molina, H.; Salem, K. (1987), Sagas, DOI 10.1145/38713.38742.

- 
Haas, A. et al. (2017), Bringing the Web up to Speed with WebAssembly, DOI 10.1145/3062341.3062363.

- 
Dorigo, M.; Bonabeau, E.; Theraulaz, G. (2000), Ant algorithms and stigmergy, DOI 10.1016/S0167-739X(00)00042-X.

- 
Heylighen, F. (2016), Stigmergy as a universal coordination mechanism I, DOI 10.1016/j.cogsys.2015.12.002.

- 
Nakajima, Y. (2026), The Log is the Agent, arXiv:2605.21997.

 

 

S.V.E. Meta-License v5.0
