# Concept Note: Whole-Object Digestion of Models and Graphs

## 1. Teacher as a typed causal multigraph

Represent the teacher as

\[
\mathcal H_T=(V,E,\tau,\psi,\mathcal R),
\]

where vertices may be neurons, heads, modules, graph nodes, stored generators or
interfaces; edges carry transport type, metric, cost and direction; and
\(\mathcal R\) contains higher-order relations such as \((Q,K)\), \((V,O)\), a
gated MLP triple, a multiplex interchange, or a repeated graph motif.

The global food field is functional, not tensor-local:

\[
R_t(x)=F_T(x)-F_{\mathcal C_t}(x).
\]

## 2. Structural candidates are not final food

The graph-bottleneck cascade produces a candidate set
\(C_{\rm struct}\).  Tarjan promotion, transport bounds and exact LP
confirmation are certificates or deferrals; overlap and optional spectral
screens are recall dials.  Therefore the cascade may propose where to inspect,
but cannot by itself decide what to digest.

For every candidate motif \(b\), run interventions on calibration and Sentinel
sets.  Attention or message magnitude is a prior, not a proof.

## 3. Ariadne thread

An Ariadne thread is

\[
\Gamma=(v_0,e_1,v_1,\ldots,e_m,v_m;
        \mathcal E,\rho,\Pi_{\rm return}),
\]

with evidence \(\mathcal E\), confidence \(\rho\), and a return certificate
\(\Pi_{\rm return}\) containing replay probes, functional checksums, rollback
deltas and provenance.

## 4. Atomic multi-site bite

A bite is a transaction over a connected or typed-hypergraph motif:

\[
b=\{(o_1,\Delta_1),\ldots,(o_k,\Delta_k)\}.
\]

Examples include all edges in a cutset, \(Q/K\), \(V/O\), a gated MLP, a
cross-layer generator family, or an interchange plus its endpoint charts.  The
bite is either committed as a whole or rolled back as a whole.

## 5. Taste

\[
\operatorname{Taste}(b)=
\frac{
\Delta D_{\rm cal}+\lambda_s\Delta D_{\rm sent}
+\lambda_r\operatorname{Reuse}(b)+\lambda_g\operatorname{Geom}(b)
}{
L_{\rm bits}(b)+\gamma C_{\rm decode}(b)+\delta C_{\rm runtime}(b)
}
-\eta\operatorname{Interference}(b)-\xi\operatorname{Uncertainty}(b).
\]

The geometry term is a candidate prior.  Sentinel damage, task residual and
interference decide acceptance.

## 6. Digestion, reconstruction and fortification are different problems

### Digestion

Find a compact executable explanation of the current graph/model:

\[
\mathcal C=\operatorname{Decode}(\mathcal Q,\{c_i\},\varepsilon).
\]

### Reconstruction

Recover structural and functional checksums from a shared motif/Queen codebook,
instance genomes, and residual edges.

### Fortification

Given a named shock family \(\mathcal S\), add or reallocate a budget \(A\):

\[
A^*=\arg\min_{|A|\le K}
D_{\mathcal S}(F_T,F_{G+A})
+\alpha\,D_{\rm signal}(A)
+\beta L_{\rm bits}(A).
\]

Maximising \(\lambda_2\), curvature, local signal preservation and task recovery
are not interchangeable objectives.  The shock and equilibrium must be named.

## 7. Detection/selection firewall

A production implementation should enforce a type-level firewall:

```text
CandidateDetector -> CandidateSet
InterventionAuditor -> Evidence
BitePlanner -> Transaction
Sentinel -> Commit | Rollback
Fortifier(shock_spec) -> RepairTransaction
```

A screen result cannot be passed directly to `commit()` or `fortify()`.

## 8. Colony memory for graphs

An `.antcolony` graph section should contain:

```text
graph_atlas/
queen_motif_codebook/
threads/
bite_transactions/
food_ledger/
residual_edges/
shock_certificates/
fortification_deltas/
functional_checksums/
```

The same ontology can encode a data graph, a neural computational graph, or a
multiplex combining both.
