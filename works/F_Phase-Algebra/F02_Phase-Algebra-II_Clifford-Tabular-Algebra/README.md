# F02 · Phase Algebra II: Clifford Tabular Algebra - A Multivector Data Model for Relational Tables, Subspace-Coupled Joint Diagonalization across Heterogeneous Dimensions, and Measured Limits (A Rust Prototype, Part II) | [wAI ~ wErrors]

> Relational tables as Clifford multivectors; subspace-coupled joint diagonalization across heterogeneous tables, measured.

| | |
|---|---|
| Track | F · Phase Algebra & Certified Numerics (Rust toolkit) |
| Original DOI, latest version | [10.5281/zenodo.21945407](https://doi.org/10.5281/zenodo.21945407) (v0.44.0, 2026-08-15) |
| Concept DOI, all versions | [10.5281/zenodo.21932855](https://doi.org/10.5281/zenodo.21932855) |
| First published on Zenodo | 2026-08-14 |
| Zenodo usage on 2026-12-18 | 153 views · 195 downloads |
| Keywords | PhaseFlow; SVD; singular value decomposition; phase locking phase; rotors Lie algebra; Clifford algebra; joint diagonalization; Phase-JADE; JADE; row-column phase signature; numerical linear algebra; matrix factorization; Rust; analog computing; photonic computing; neuromorphic hardware; Mach-Zehnder interferometer; golden angle; complex SVD; Tucker decomposition; higher-order SVD; independent component analysis; blind source separation; Lie group methods; geometric algebra; Kogbetliantz method; Jacobi rotations; multivector; bivector; relational data; tabular data; data model; functorial data model; category theory; Plücker coordinates; Gram matrix; effective rank; participation ratio; ridge regression; kernel methods; negative results; reproducibility; kernel ridge regression; anisotropic regularization; QR decomposition; heterogeneous dimensions; orthogonal Procrustes; transfer learning; missing data; benchmarking; test matrices; Pei matrix; Kahan matrix; Hilbert matrix; Amari performance index; condition number; numerical validation |

## Files

- `F02_Phase-Algebra-II_Clifford-Tabular-Algebra_v0.44.0.pdf`
- `earlier-versions/v0.30.3_21932856/Clifford_Tabular_Algebra_Multivector_Data_Model_and_Measured_Limits.tex`
- `earlier-versions/v0.30.3_21932856/F02_v0.30.3_Clifford_Tabular_Algebra_Multivector_Data_Model_and_Measured_Limits.pdf`
- `earlier-versions/v0.30.3_21932856/lie_cliffalg_analog_svd_v0.30.3.zip`
- `earlier-versions/v0.30.3_21932856/make_figures2.py`
- `earlier-versions/v0.33.0_21934111/lie_cliffalg_analog_svd_v0.33.0.zip`
- `earlier-versions/v0.34.0_21937873/lie_cliffalg_analog_svd_v0.34.0.zip`
- `earlier-versions/v0.35.0_21938227/lie_cliffalg_analog_svd_v0.35.0.zip`
- `earlier-versions/v0.35.0_21938227/lie_cliffalg_analog_svd_v0.41.0.zip`
- `earlier-versions/v0.42.0_21944430/lie_cliffalg_analog_svd_v0.42.0.zip`
- `supplementary/Clifford_Tabular_Algebra_Subspace_Coupled_Joint_Diagonalization.tex`
- `supplementary/F02_fig2_bivector.pdf`
- `supplementary/F02_fig2_indices.pdf`
- `supplementary/F02_fig2_layers.pdf`
- `supplementary/F02_fig2_subspace.pdf`
- `supplementary/dao.zip`
- `supplementary/lie_cliffalg_analog_svd_v0.44.0.zip`
- `supplementary/make_figures2.py`

`zenodo-original/` holds the original Zenodo description and full metadata of every version, unchanged.

## Versions

| Version | Published | DOI |
|---|---|---|
| v0.30.3 | 2026-08-14 | [10.5281/zenodo.21932856](https://doi.org/10.5281/zenodo.21932856) |
| v0.33.0 | 2026-08-14 | [10.5281/zenodo.21934111](https://doi.org/10.5281/zenodo.21934111) |
| v0.34.0 | 2026-08-14 | [10.5281/zenodo.21937873](https://doi.org/10.5281/zenodo.21937873) |
| v0.35.0 | 2026-08-14 | [10.5281/zenodo.21938227](https://doi.org/10.5281/zenodo.21938227) |
| v0.41.0 | 2026-08-15 | [10.5281/zenodo.21943630](https://doi.org/10.5281/zenodo.21943630) |
| v0.42.0 | 2026-08-15 | [10.5281/zenodo.21944430](https://doi.org/10.5281/zenodo.21944430) |
| v0.44.0 | 2026-08-15 | [10.5281/zenodo.21945407](https://doi.org/10.5281/zenodo.21945407) |

## Related works in this archive

- **F01** Phase Algebra I: Matrices as Clifford Multivector Networks & Phase-Rotor Methods for SVD and Joint Diagonaliza
- **F03** Phase Algebra III: Out-of-Core Streaming and Canonical Factorization of Ultra-Large Data via Clifford Subspace
- **F04** Phase Algebra IV: Kernel. A Scriptural Motivation for Phase Tuning in the Singular Value Decomposition (Design
- **F05** Phase Algebra V: The Epistemic Engine — From Scriptural Heuristics and Rotor Calculus to Negative-Space Scienc
- **F06** sve
- **F07** NP → P → O(1)? Child → Adult → God: On the Ontology of Observer Passports, Geometric Lifts, and the Fallacy of
- **F08** The Language of Adam: an integral architecture for one typed language across modalities via Phase Algebra (wor
- **F09** ADAM: A Unified Language for Executable Ontologies and Proof-Carrying Revision [conept; prior art]

## Original Zenodo description (latest version, verbatim text)

Description / Abstract

Part I of this work read a matrix as a network of Clifford multivectors and built phase-rotor solvers on that reading. This note asks whether the same mental model extends to the foundational object of modern data systems: the relational table.

We establish the geometric ontology:

- 
Columns are basis generators ($e_1, \dots, e_d$).

- 
Rows are grade-1 multivectors in a Euclidean $\mathcal{C}\ell(d, 0)$ Clifford algebra.

- 
Schemas are blades.

Rather than asserting theoretical equivalence, we implement and empirically measure the consequences of this representation.

Key Findings & Measured Results

- 
Row vs. Column Geometry (Dual vs. Primal):

Which generator family is wedged decides the contraction index. The geometric product of two rows yields the classical linear kernel ($x_i \cdot x_j$), providing sample–sample structure ($n \times n$). Conversely, the product of two columns provides the feature–feature correlations ($d \times d$) required by the normal equations.

- 
Closed-Form Bivector Energy:

The total pairwise bivector energy computed in $\mathcal{O}(n^2 d^2)$ has an exact closed form:

$$\mathcal{E}_{\wedge} = \frac{1}{2} \left[ (\text{tr}\,G)^2 - \Vert{}G\Vert{}_F^2 \right]$$

where $G = X X^T$ (or $X^T X$). This equals the second elementary symmetric polynomial of the covariance spectrum, reducing computation to $\mathcal{O}(n d^2)$. It is invariant to whether rows or columns are wedged, and the normalized column-wedge ratio is shown to equal $\text{PR} - 1$ (where $\text{PR}$ is the participation ratio).

- 
Rectangular SVD vs. Gram Squaring:

The natural "avoid squaring the condition number" route initially showed a $50\text{--}96\%$ reconstruction error. Diagnosing this revealed a missing rectangular exact solver (rather than a flaw in the principle). Introducing direct rectangular QR reduction (solve_rectangular) resolved this, achieving machine precision ($< 10^{-10}$) and outperforming the Gram route by three orders of magnitude on ill-conditioned features ($3.3 \times 10^{-9}$ vs. $1.1 \times 10^{-6}$ residual).

- 
Subspace-Coupled Joint Diagonalization (Heterogeneous JADE):

When multiple tables share only a subset of columns, they form a family of matrices sharing only a subset of generator axes. We formulate Subspace-Coupled JADE: a shared axis pair receives a single rotation angle computed and applied only to matrices observing both axes at their local indices. We demonstrate that the alternative—padding into a single ambient space—artificially fabricates energy on unmeasured axes.

Architecture & Tabular Geometry

We argue for a two-layer architecture:

- 
Discrete Layer: Relational semantics, key lookups, and schemas are rigorously maintained within a functorial data model.

- 
Geometric Layer: Clifford multivector geometry operates directly on the numeric feature substrate.

Practical capabilities enabled by this geometry include:

- 
Dual/Primal Dispatch: Automatic routing based on table aspect ratio ($n \gg d$ vs. $d > n$).

- 
Missingness by Subspace Projectors: Robust pairwise deletion preserving multivector norms.

- 
Label-Free Domain Transfer: Orthogonal Procrustes rotor alignment across shared subspaces.

- 
Directed-Flow Diagnostics: Temporal circulation statistics utilizing bivector orientation rather than magnitude.

 

Code: https://github.com/skovnats/lie_cliffalg_analog_svd
