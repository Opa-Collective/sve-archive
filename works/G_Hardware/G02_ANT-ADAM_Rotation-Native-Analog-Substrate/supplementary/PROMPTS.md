# PROMPTS.md

# ANT-ADAM LLM Reading and Research Prompts

These 12 prompts are ordered from a general overview to deep mathematical, systems, and hardware analysis.

Use the ANT-ADAM paper as the primary source. Ask the LLM to distinguish clearly among:

- exact mathematical statements;
- results demonstrated by the software prototypes;
- architecture hypotheses;
- research targets;
- quarantined speculation.

The prompts are written so that the paper can be attached directly to an LLM conversation.

---

## 1. General Overview

Read the attached ANT-ADAM paper and explain its central idea to an educated reader who is not a specialist in machine learning or computer hardware.

Please explain:

- what ANT is;
- what ADAM is;
- what the `.antcolony` format is;
- why direction, scale, route, residual, and provenance are separated;
- what problem the synthesis is trying to solve;
- what has already been demonstrated and what remains hypothetical.

End with a five-sentence summary and avoid presenting target performance as measured fact.

---

## 2. Explain the Paradigm Shift by Analogy

Explain ANT-ADAM through one coherent analogy, but map every part of the analogy back to a precise technical object.

Cover:

- infrastructure;
- an ant as a finite-lifetime information carrier;
- food as measured residual information;
- scouts and harvesters;
- pheromone as validated memory;
- Queen codebooks and ordered genomes;
- the ADAM photonic rotation engine;
- crossbar scaling;
- Sentinel validation and rollback.

Clearly state where the analogy stops being technically accurate.

---

## 3. ANT vs. Gradient Descent and Backpropagation

Compare ANT-BP, ANT-Hybrid, ANT-SF, and ANT-ZO with standard backpropagation, SGD, and Adam.

Answer the following precisely:

1. Is ANT-BP mathematically different from reverse-mode differentiation or mainly a coordinate reparameterization?
2. When does ANT preserve the exact gradient?
3. When does it deliberately change the optimizer or route?
4. What does “one reality, two timescales” mean computationally?
5. Why do many ants not require one full objective evaluation per ant?
6. When should correct backpropagation remain the preferred method?
7. In which failure regimes could ANT-Hybrid or ANT-ZO be useful?

Provide a comparison table and identify any claims that would require new experiments.

---

## 4. System Stack and Component Map

Construct a complete component map of the ANT-ADAM stack.

For each item below, identify its mathematical role, serialized representation, runtime owner, hardware mapping, and validation requirement:

- direction `u`;
- log-scale `lambda`;
- shared field;
- route and tangent anchor;
- Queen codebook;
- sparse ordered genome;
- residual crumbs;
- chart or metric atlas;
- Sentinel state;
- pheromone and reliability;
- mutation journal;
- photonic MZI mesh;
- crossbar scaling;
- digital host and compiler;
- attestation and fallback.

Then describe one token or inference request from load to execution, validation, and journaling.

---

## 5. Deep Dive: One Reality, Two Timescales

Analyze the “one reality, two timescales” principle mathematically and computationally.

Start from a shared measured field `g` and a partition into bites `b_1, ..., b_M`.

Discuss:

- exact conservation when the bites sum to `g`;
- unbiased carrier aggregation;
- why carrier error can decrease with population without additional objective calls;
- field staleness;
- partial observability;
- scout budgets;
- false confidence and multimodal directions;
- how fast waves differ from slow validated pheromone;
- how this principle could map to CPU threads, SIMD, distributed workers, and ADAM hardware.

Propose a minimal reproducible experiment and specify every required metric.

---

## 6. `.antcolony` as an Executable Model Contract

Review the `.antcolony` idea as if you were designing a real model format and runtime.

Explain why a flat tensor checkpoint may be insufficient for:

- shared charts;
- generator codebooks;
- ordered noncommuting genomes;
- residual corrections;
- Sentinel state;
- provenance;
- mutation and rollback.

Design a production-ready v1 schema covering:

- deterministic manifests;
- memory-mapped binary blocks;
- operator registry;
- sharding and partial loading;
- signatures and trust roots;
- delta transactions;
- cross-language conformance;
- compatibility with Safetensors and GGUF;
- denial-of-service and malicious-file protections.

Use the prototype’s positive and negative results, especially the fact that smaller storage did not produce faster generic runtime.

---

## 7. Mathematical Audit of the Rotation-Scale-Residual Contract

Perform a rigorous mathematical audit of the synthesis.

Analyze the following objects and equations:

- `g = exp(lambda) u`;
- ordered products of `exp(alpha_i G_i)` with `G_i` in `so(d)`;
- simultaneous flow versus chronological composition;
- SVD `W = U Sigma V*`;
- rank-K truncation;
- explicit residual correction;
- activation-weighted/SPD low-rank approximation;
- minimum-description objective with task and Sentinel distortion.

Identify:

- exact identities;
- assumptions needed for each proposition;
- gauge or chart ambiguities;
- noncommutativity risks;
- endpoint-versus-path errors;
- conditions under which a generator dictionary is identifiable;
- cases in which ordinary INT4/INT8 or SVD must remain superior.

Rewrite any overstrong statement into a theorem, proposition, conjecture, or engineering hypothesis with explicit assumptions.

---

## 8. Hardware Audit of ADAM

Act as a mixed-signal, photonic, and computer-architecture reviewer.

Audit the feasibility of mapping ANT to ADAM through:

- photonic MZI unitary meshes;
- crossbar scaling and matrix-vector multiplication;
- complex/polar representation;
- CORDIC interfaces;
- rotation-based KV quantization;
- dynamic rank;
- recurrent physical state;
- hardware-aware distillation;
- digital RISC-V/VLIW control-plane;
- ADC/DAC boundaries;
- optical PUF and measured boot.

For every component, classify it as:

1. demonstrated independently;
2. plausible but unintegrated;
3. a major engineering risk;
4. unsupported or speculative.

Pay special attention to conversion energy, calibration, phase drift, endurance, yield, inter-die signaling, sim-to-real mismatch, and physical side channels.

---

## 9. Reproducible Benchmark and Falsification Plan

Design a complete benchmark program that could confirm or falsify ANT-ADAM.

Use a staged sequence:

- small public MLP/CNN;
- open transformer block;
- 0.5B-scale language model;
- software fused kernels;
- differentiable ADAM emulator;
- FPGA or photonic testbed;
- physical rotation-scale prototype.

For each stage specify:

- baselines;
- datasets and prompts;
- calibration and sealed Sentinel sets;
- exact quality constraints;
- storage accounting;
- load time;
- latency;
- throughput;
- power;
- joules per token;
- candidate-scoring cost;
- compiler time;
- calibration time;
- failure and rollback rates;
- seeds and statistical tests.

Define in advance what result would count as failure, partial success, strong success, and a breakthrough.

---

## 10. KPI, Cost, and Scaling Model

Build a quantitative performance model for ANT-ADAM without inventing measured results.

Derive symbolic expressions for:

- total colony bytes;
- codebook amortization;
- chart overhead;
- residual bytes;
- token latency;
- throughput;
- ADC/DAC energy;
- mesh and crossbar energy;
- verification overhead;
- energy per verified useful token;
- cost per million tokens.

Compare the expected scaling behavior with:

- dense FP16/BF16 inference;
- strong FP8/FP4/INT4 inference;
- ordinary low-rank compression;
- rotation-based KV quantization;
- mixture-of-experts routing.

Create conservative, strong, and stretch target scenarios. Mark every numerical assumption and run a sensitivity analysis showing which variable most strongly determines success.

---

## 11. Design a First ANT-ADAM Chip and Compiler

Propose the smallest credible hardware prototype that could test the central thesis.

The design should include:

- a digital host or FPGA control-plane;
- a programmable rotation block, photonic if available or an accurate emulator if not;
- diagonal/radial scaling;
- low-rank and sparse residual paths;
- a `.antcolony` loader;
- a typed operator registry;
- a wide instruction or microprogram format;
- Sentinel mode switching;
- deterministic replay and measurement hooks.

Specify:

- block diagram;
- instruction fields;
- memory hierarchy;
- calibration loop;
- fallback path;
- supported operators;
- test model;
- fabrication or prototyping route;
- expected bottlenecks;
- minimum pass criteria.

Do not add quantum, p-adic, HoTT, or other ADAM-PentaD extensions unless they are placed in a clearly separated future-work appendix.

---

## 12. Adversarial Expert Review and Research Agenda

Act as a joint panel consisting of:

- a mathematical optimization researcher;
- a geometric deep learning researcher;
- a compiler engineer;
- a photonic hardware architect;
- an analog in-memory computing researcher;
- an ML systems benchmark expert;
- a formal verification and security researcher.

Produce the deepest possible review of the ANT-ADAM paper.

Your report must include:

1. the three strongest original ideas;
2. the three strongest already-supported results;
3. the five most serious mathematical weaknesses;
4. the five most serious hardware risks;
5. the strongest competing explanations for the prototype results;
6. claims that should be weakened or removed;
7. missing related-work families;
8. the decisive experiment that would change expert belief;
9. a theorem and proof agenda;
10. a 24-month implementation roadmap;
11. a publication decomposition into focused papers;
12. a final probability-weighted assessment of outcomes ranging from “useful format only” to “new accelerator class.”

Separate evidence, inference, and speculation in every section. Be critical but constructive, and do not mistake unusual terminology for either proof of novelty or proof of error.
