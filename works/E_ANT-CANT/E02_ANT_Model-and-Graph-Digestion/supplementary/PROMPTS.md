# PROMPTS — ANT Model & Graph Digestion

Use these prompts with an LLM together with the paper and result files.  Ask it
to cite exact sections/tables and distinguish measured results from proposals.

1. **Core thesis audit**  
   Explain why a tensor, edge, attention head and functional motif are different
   candidate units of digestion.  Identify every assumption required to move
   from local reconstruction to whole-model fidelity.

2. **Detection/selection firewall**  
   Reconstruct the graph-bottleneck cascade and mark which stages certify,
   defer, or can lose recall.  Explain why a candidate detector must not directly
   commit a bite or fortification.

3. **Synthetic experiment audit**  
   Read the code and CSVs.  Verify the planted useful routes, rare route and
   decoy.  Check whether the reported zero MSE follows from leaked ground truth
   or from the stated Sentinel/intervention scores.

4. **Alternative explanations**  
   Propose at least five reasons Ariadne may win on this family that would not
   transfer to real graphs.  Design one falsification experiment per reason.

5. **Graph reconstruction**  
   Audit the 6.04x codebook accounting.  Recalculate every byte assumption and
   compare it with a real serialized implementation using varints, CSR,
   graph grammars and general-purpose compression.

6. **Fortification conflict**  
   Explain why the method with the best lambda2 need not have the best rare-task
   recovery.  Design common-route, rare-route, contagion and dynamic-shock tests.

7. **Multiplex extension**  
   Incorporate interchange bottlenecks, support locality, transfer cost and the
   supra-Fiedler mode flip.  State which per-layer shortcuts become invalid.

8. **Small-model experiment**  
   Design a reproducible GNN or modular Transformer experiment that jointly
   digests the data graph and computational graph.  Include baselines, budgets,
   rare Sentinels and teacher-unloaded execution.

9. **Learned Queen codebook**  
   Specify a differentiable motif dictionary with assignment, amplitude,
   ordering, context gates, residuals, canonicalization and rollback.  Explain
   how to prevent duplicate or destructive shared generators.

10. **Theory**  
    Attempt a PAC-Bayes/MDL analysis in which the graph/Queen codebook is a prior,
    sparse genomes are posterior descriptions and Sentinel loss is empirical
    risk.  Clearly label unproved steps.

11. **Runtime and format**  
    Extend `.antcolony` to store graph atlases, motif grammars, thread evidence,
    food ownership, shock certificates and fortification deltas.  Estimate the
    decode and update costs on CPU, GPU and graph accelerators.

12. **Hostile reviewer**  
    Write the strongest possible review arguing that the paper combines known
    curvature screening, motif compression, pruning and rewiring without a new
    theorem.  Then write a revision plan that narrows and strengthens the
    defensible integrated contribution.
