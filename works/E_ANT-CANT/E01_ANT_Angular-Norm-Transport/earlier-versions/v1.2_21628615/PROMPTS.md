# ANT v1.2 — LLM Reading Prompts

These prompts are designed for readers who want to understand **ANT: Angular-Norm Transport for Neural Optimization** quickly with the help of an LLM.

## Recommended grounding instruction

Attach the ANT v1.2 PDF (or provide the LaTeX source) and prepend this instruction to any prompt below:

> Use the attached ANT v1.2 paper as the primary source. Preserve its terminology and distinctions. Cite the relevant section names, equations, propositions, algorithms, and experiment tables whenever possible. Clearly separate: (1) statements proved or directly demonstrated in the paper, (2) design hypotheses, (3) your own interpretations or proposed extensions. Do not reinterpret ANT as classical Ant Colony Optimization, and do not claim that the paper proves universal superiority over backpropagation, Adam, active learning, or GPUs.

---

## Basic — conceptual foundation

### 1. What is an “ant” in ANT?

> Explain ANT v1.2 to a technically literate reader in plain English. Define the paper’s ontology of infrastructure, ant/agent, cargo, food, pheromone, graph wave, colony, and nest. Emphasize why an ant is not a neuron, weight, gradient tensor, or classical ACO particle. End with one compact end-to-end example of an ant being born, finding information, communicating it, returning credit, and dying.

### 2. Why separate direction and magnitude?

> Explain the angular–log-norm representation g = exp(lambda)u. Show how exact polar backpropagation reconstructs ordinary reverse-mode differentiation, where vanishing and explosion appear in these coordinates, and what numerical or architectural advantages the separation may provide. Explicitly state what this coordinate change does not solve.

### 3. What are the continuous and discrete realizations?

> Compare the two literal realizations of ANT: continuous-ray agents in a unit tangent sphere bundle and discrete attention agents walking on an augmented graph. Explain their state spaces, allowed movements, how they detect food, and how information returns to parameters. Provide a side-by-side conceptual table and identify situations where each realization may be preferable.

---

## Intermediate — mechanisms and system design

### 4. How does shared food-field harvesting work?

> Explain ANT-SF in detail. Distinguish scouts from harvesters and derive why a small scout basis can measure a common low-dimensional secant field while many standardized harvesters transport signed unit bites without additional objective evaluations. Explain how query complexity depends on the number of scouts rather than colony size, and use the v1.2 experiments to quantify the observed savings and limitations.

### 5. How does ANT decide which signals to trust?

> Explain the reliability gate, provenance labels, estimator-specific return operators, acceptance tests, and descent safeguard in ANT. Compare exact, surrogate, forward-mode, zeroth-order, and structural packets. Describe how the framework prevents a structural anomaly, a misleading straight-through gradient, or an unverified swarm consensus from silently becoming an authoritative parameter update.

### 6. What are visible food, potential food, and trail collapse?

> Explain learning in ANT v1.2 as distributed residual harvesting under partial observability. Distinguish the unknown environment, observed dataset, visible residual food, and the bounded potential-food field built from uncertainty, novelty, coverage deficits, and structural signals. Explain why food is not a fixed conserved pie and how the paper interprets overfitting as trail collapse. Relate this interpretation to the partial-observability experiment.

---

## Advanced — mathematics and architecture

### 7. Derive the standardized-bite estimator

> Reconstruct the mathematical derivation of standardized bites in ANT-SF. Starting from scout coefficients q_j and unit basis directions b_j, derive the sampling distribution, the bite variable, the scaled colony aggregate, its unbiasedness for the shared projected field, and the O(1/M) mean-square error bound. State all assumptions and explain what the theorem does and does not imply for optimization convergence.

### 8. Analyze pheromone–wave communication

> Analyze ANT’s two-timescale communication system mathematically and computationally. Explain the fast damped graph-wave alert, the slow reward-validated evaporating pheromone, their respective state variables, stability or dissipation results, and why they should not be collapsed into one memory mechanism. Propose a minimal sparse implementation and identify its communication and synchronization costs.

### 9. Position ANT relative to existing optimization methods

> Write a rigorous comparative review of ANT v1.2 against backpropagation, SGD/Adam, normalized-gradient methods, natural-gradient/preconditioned optimization, feedback alignment, synthetic or forward gradients, zeroth-order optimization, active learning, graph neural message passing, and classical ACO. For each comparison, identify overlap, genuine difference, likely prior-art risk, and the strongest defensible novelty claim supported by the paper.

---

## Research and audit — selected prompts

### 10. Does ANT reduce dependence on large GPUs?

> Evaluate the paper’s CPU-parallel and hardware-democratization hypothesis without hype. Separate dense forward-model computation from optimization-control computation. Analyze which ANT operations can be vectorized, batched, made asynchronous, distributed across CPU cores, or mapped to specialized hardware, and which operations may still require accelerators. Use the reported CPU experiments only for the narrow claims they support, then design a fair CPU-versus-GPU benchmark with wall-clock, energy, memory, communication, objective-query, and model-quality metrics.

### 11. Try to falsify the paper

> Act as a skeptical NeurIPS/ICML reviewer. Identify the strongest contributions, hidden assumptions, possible mathematical gaps, confounders in the toy experiments, missing baselines, scalability bottlenecks, and claims that require softer wording. Propose the smallest set of decisive experiments that could falsify ANT-BP, ANT-SF, ANT-GW, and the partial-observability interpretation independently.

### 12. Design the next implementation

> Propose a concrete ANT v1.3 implementation roadmap for a real neural-network task. Select one tractable setting such as low-bit networks, discrete bottlenecks, hardware-in-the-loop control, sparse mixture-of-experts routing, or representation-level active learning. Specify blocks, scout bases, ant packet schema, bite standardization, pheromone and graph-wave storage, reliability calibration, sentinel tests, CPU/GPU division of labor, baselines, ablations, success criteria, and failure criteria. Keep every proposed addition distinguishable from what ANT v1.2 has already proved or tested.

---

## Suggested reading paths

- **10-minute overview:** Prompts 1, 2, and 6.
- **Implementation overview:** Prompts 4, 5, and 12.
- **Mathematical review:** Prompts 2, 7, and 8.
- **Critical evaluation:** Prompts 9, 10, and 11.
